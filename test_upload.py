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

from misc import post_json_to_secopera_database
import json


with open("results/results.json") as f:
    data = json.load(f)

#print(data)

#data = {"cognitive": "blabla 1", "application":" blabla 2", "device": "blabla 3", "network": "blabla 4"}
post_json_to_secopera_database(data)
