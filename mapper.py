# Copyright 2026 Thales
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#  https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""
Created on Thu Aug 29 10:44:38 2024
Author: Boussad ADDAD @ CortAIx Labs - Thales
"""


import sys, csv, json, argparse
import pandas as pd
from my_utils import call_llm
from misc import load_components, post_json_to_secopera_database

def map_tools(decomposition_dir, tools_file, chatbot_url, chatbot_model, chatbot_access_key, max_token = 2000, upload = False):
    df = pd.read_csv(tools_file, sep = ";", encoding='ISO-8859-1')
    print("\n ******** TOOLS TABLE ******** \n", df)
    # df = df.to_dict()
    tools = df['Tool'].to_list()
    owners = df['Owner'].to_list()
    layers = df['Layer'].to_list()
    situations = df['Situation'].to_list()
    git_repos = df['Git_repo'].to_list()

    tools_per_layer = {"device": "", "application": "", "cognitive" : "", "network": ""}

    for i, tool in enumerate(tools):
        layer = layers [i].lower()
        if tools_per_layer[layer] == "":
            tools_per_layer[layer] = "\n**The list of hardening tools to select from WHEN RELEVANT are:**" 

        tool_info = f"\n---\n[Tool ID]: {i}\n[Name]: {tool}\n[Function]: {situations[i]}\n[Owner]: {owners[i]}\n[Git repo]: {git_repos[i]}" 
        tools_per_layer[layer] += tool_info


    components = load_components(decomposition_dir)

    layers = ['device', 'application', 'network', 'cognitive']
    target_info = {}
    for layer in layers:
        text = "**The main components of the TARGET that has to be hardened to be more secure are:**"
        MIN_INFO_LEN = len(text)
        for lib in components[layer]:
            text += "\n----\n[NAME]: " + lib['name'] + "\n[Description]: " + lib['description']
            if 'features' in lib.keys():
                text += "\n[Features]: " + ';'.join(lib['features'])
            if 'language_written_on' in lib.keys():
                text += "\n[Languages]: " + ';'.join(lib['language_written_on'])
            if 'protocols' in lib.keys():
                text += "\n[Protocols]: " + ';'.join(lib['protocols'])
        target_info[layer] = text

    #print("target info: ", target_info)

    instruction = f"""Bellow you are given:
        - The main components of a TARGET system that is potentially vulnerable and therefore needs to be hardened to be more secure.
        - A list of tools that can be used for hardening.
    You are security auditing expert. Your role is to analyze ALL the TARGET components and select from the tools that are RELEVANT. If you select a tool, say why it is relevant and recall the tool information. 

    """

    #print(instruction)
    results = {}
    for layer in layers:
        if len(target_info[layer]) > (MIN_INFO_LEN + 1):
            prompt = instruction
            prompt += target_info[layer] + '\n' + tools_per_layer[layer]
    
            #print(prompt)
            response = call_llm(prompt, chatbot_url, chatbot_model, max_tokens = max_token)
            results[layer] = response
            print("\n ****** Chatbot's response ***** \n", response)
        else:
            mess = f"\n\n WARNING !!!!! There is no component to be hardened at '{layer}' layer!"
            print(mess)
            results[layer] = mess

    json.dump(results, open("results/results.json", "w"), indent = 3)

    # Post the data to SecOPERA platform
    if upload:
        post_json_to_secopera_database(results)


if __name__=="__main__":   
    
    

    parser = argparse.ArgumentParser()
    
    parser.add_argument("decomposition_file", default="assets/decomposition_template.json", type=str,
                        help="The path to the file containing the decomposition engine result (JSON file)")
    
    parser.add_argument("chatbot_url", default="http://localhost:8008/v1", type=str,
                        help="The URL of the chatbot to request")

    parser.add_argument("chatbot_model", default="Qwen2.5-Coder-7B-Instruct", type=str,
                        help="The chatbot model to request")
    
    parser.add_argument('access_key', default="", type=str,
                        help="The key to access the chatbot")

    parser.add_argument('tools_inventory', default="assets/tools.csv", type=str,
                        help="The path to the CSV file listing the tools - look at assets/tools.csv for an example")


    parser.add_argument('--max_token', default=2000, type=int,
                        help="The chatbot response maximum length (in tokens number)")

    parser.add_argument('--upload', default=False, type=lambda x: (str(x).lower() == 'true'),
                        help="Upload the recommendations to the Secopera Platform")
    


    args = parser.parse_args()
    
    
    decompo_file =  args.decomposition_file
    chat_url =  args.chatbot_url
    chat_model = args.chatbot_model
    chat_key = args.access_key
    tools_file = args.tools_inventory
    max_token = args.max_token
    upload = args.upload

    map_tools(decompo_file, tools_file, chat_url, chat_model, chat_key, max_token = max_token, upload = upload)
