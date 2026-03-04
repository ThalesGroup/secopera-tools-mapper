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
Created on Tue Jul 30 15:27:51 2024
Author: Boussad ADDAD @ CortAIx Labs - Thales
"""

import os, csv, shutil
import base64
import json
import requests
import glob
import config



def load_components(files_dir):
    print("\n\n")

    csv_files, names = get_files_list(files_dir, formats = ['csv'])

    components = {}
    for csv_file in csv_files:
        layer = csv_file.split('_')[-1][:-len(".csv")]
        print(f"Layer: {layer}, Decomposition engine file: {csv_file}")
        components[layer] = []
        reader = csv.DictReader(open(csv_file))
        for d in reader:
            #print("\n", f"{d}")
            components[layer].append(d)

    return components


def log_results(log_file, txt, mode = 'w'):
    with open(log_file, mode, newline='') as file:
        writer = csv.writer(file, escapechar=' ', quoting = csv.QUOTE_NONE)
        writer.writerow([f'{txt}'])
        file.close()



def get_exp_index(experiences_dir = "runs/train"):
    subfolders = [ f.path for f in os.scandir(experiences_dir) if f.is_dir()]
    
    subfolders_names_indices = sorted([int(s.split("/")[-1][len("exp"):]) for s in subfolders])
    exp_index = -1
    for i in range(1, len(subfolders_names_indices) + 1):
        if i in subfolders_names_indices:
            pass
        else:
            exp_index = i
            break
    if exp_index == -1:
        exp_index = len(subfolders_names_indices) + 1
        
    exp_index = str(exp_index)
    #create the exp directory
    new_exp_dir = experiences_dir + "/exp" + exp_index
    os.mkdir(new_exp_dir)
    
    if "train" in experiences_dir:
        os.mkdir(new_exp_dir + "/checkpoints")
        os.mkdir(new_exp_dir + "/data")
    
    shutil.move(experiences_dir + "/tmp.json", new_exp_dir + "/opt.json") 
    
    return exp_index


def encode_file_to_json(data, path_to_file):
    # Step 1: Encode the image in base64
    with open(path_to_file, "rb") as file:
        encoded_file = base64.b64encode(file.read()).decode('utf-8')

    # Step 2: insert the data in the dictionary
    data["image_base64"] =  encoded_file
    
    return data
    

def post_json_to_secopera_database(data):
    
    base_url = config.BASE_URL          # SecOPERA Endpoint URL
    project_id = config.PROJECT_ID
    component_id = config.COMPONENT_ID
    tool_id = config.TOOL_id
    layer_id = config.TOOL_LAYER
    
    formated_data = {
        "runs":[
            
              data
                
            ]
        }
    
    formated_data2 = {
        "runs": [
            {
                "data": data
                }
            ],
        "kpiResults": [
            {
                "kpiId": "string",
                "testerAchievedValue": "string",
                "devAchievedValue": "string"
                }
            ]
        }

    endpoint = f"{base_url}/{project_id}/{component_id}/{tool_id}/{layer_id}"
    print(endpoint)

    # Headers for the request (if needed)
    headers = {
        "Content-Type": "application/json",
        # Add any other required headers here, like Authorization if needed
        # "Authorization": "Bearer your_access_token",
    }

    # Make the POST request
    response = requests.post(endpoint, headers=headers, json=formated_data)

    # Check the response
    if response.status_code == 200:
        print("Data posted successfully!")
    else:
        print(f"Failed to post data. Status code: {response.status_code}")
        print(f"Response: {response.text}")




def get_files_list(exp_dir = "runs/train/exp2", formats = ["png", "json", "zip"]):
    a = []
    for fm in formats:
        a+= glob.glob(exp_dir + "/*." + fm)
    
    names = [s.split('/')[-1] for s in a]
    return a, names



def post_files(data, exp_dir, formats = ["png", "json", "zip", "csv", "pk"], post = False):
    paths, names = get_files_list(exp_dir, formats = formats)

    for path, name in list(zip(paths, names)):
        data["File_info"] = name
        data = encode_file_to_json(data, path)
        if post:
            print(f"posting file: {name}")
            post_json_to_secopera_database(data)













