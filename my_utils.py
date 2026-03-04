# Copyright 2024 Thales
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

import csv
import requests
import json
import httpx
from openai import OpenAI

def call_llm(prompt, url, model, max_tokens = 200):
    # Set OpenAI's API key and API base to use vLLM's API server.
    openai_api_key = "EMPTY"
    openai_api_base = url #"http://localhost:7008/v1"
 
    client = OpenAI(
        api_key=openai_api_key,
        base_url=openai_api_base,
    )

    chat_response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt},
        ],
        max_tokens=max_tokens,
        temperature=0.6,
        top_p=0.95,
        extra_body={
            "top_k": 20,
        },
    )
      
    return chat_response.choices[0].message.content 


def call_llm1(prompt, url, model = "mistralai/Mistral-Small-3.2-24B-Instruct-2506"):

    # url = 'http://localhost:8000/v1/chat/completions'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer token'
    }
    data = {
        "model": model + '/chat/completions',
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = httpx.post(url, headers=headers, json=data)

    return response.json()


def call_llm2(prompt, url, model = ""):
    headers = {"Content-Type": "application/json"}
    data = {
        "model": model + '/chat/completions',
        "prompt": prompt,
        "max_tokens": 100,
        "temperature": 0
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))

    return response.json() #["choices"][0]["text"]



