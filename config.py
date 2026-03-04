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

import os


TOOL_LAYER = "COGNITIVE"
TOOL_URL = "https://github.com/ThalesGroup/secopera-evade-ML"


BASE_URL = os.environ.get('PLATFORM_URL')
PROJECT_ID = os.environ.get('PROJECT_ID')
COMPONENT_ID = os.environ.get('COMPONENT_ID')
TOOL_id = os.environ.get('TOOL_ID')

