# Secure Module Pool tools mapper
The current tool mapper is like a  recommendation engine that relies upon a chatbot (remote or local) to find/propose the relevant tools from the Secure Module Pool of SecOPERA project to harden the components of a given system. 
The chatbot analyzes a CSV file listing the main components of a target system that potentially needs to be hardened. 
This file is not part of the current mapper. It is obtained using the Decomposition Engine of the [SecOPERA project framework](https://github.com/EU-SecOPERA).  
Any chatbot that is used here is independent from the mapper code and holds its own license. 

## Install

Create a virtual env and install the needed packages (tested with python=3.10)

```
python -m venv mapper_env
source activate mapper_env

pip install -r requirements.txt
```


## Usage

If a chatbot is already available (ex: ChatGPT), the use of the mapper is straightforward using script mapper.py. Else, check the section bellow dedicated to launching a server locally.

usage: mapper.py [-h] [--max_token MAX_TOKEN] decomposition_file chatbot_url chatbot_model access_key tools_inventory

* positional arguments:

    **decomposition_files dir**    *The path to the directory containing the decomposition engine result (CSV files)*

    **chatbot_url**           *The URL of the chatbot to request*

    **chatbot_model**         *The chatbot model to request*

    **access_key**            *The key to access the chatbot*

    **tools_inventory**       *The path to the CSV file listing the tools - look at assets/tools.csv for an example*

* options:

    **-h, --help**            *show this help message and exit*

    **--max_token** MAX_TOKEN   *The chatbot response maximum length (in tokens number)*

**Example:**

```
python mapper.py assets/decompositionResults http://localhost:7008/v1 Qwen2.5-Coder-7B-Instruct "" assets/tools.csv --max_token=2000

or 

python mapper.py assets/decompositionResults http://localhost:8008/v1 openai/gpt-oss-120b "" assets/tools.csv --max_token=2000 --upload=true

```


## (Optional) Launch a chatbot locally
```
CUDA_VISIBLE_DEVICES=7, vllm serve checkpoints/Qwen2.5-Coder-7B-Instruct/ --port 7008 --served-model-name Qwen2.5-Coder-7B-Instruct
```

### Check the chatbot is running
Check available models:

```
curl http://localhost:7008/v1/models
```

### Request the chatbot

Request the chatbot (must use the good model name, the same used when lauchning vllm server):

```
curl http://localhost:7008/v1/chat/completions -H "Content-Type: application/json" -d '{
  "model": "Qwen2.5-Coder-7B-Instruct",
  "messages": [
    {"role": "user", "content": "Give me a short definition of AI"}
  ],
  "temperature": 0.7,
  "top_p": 0.8,
  "top_k": 20,
  "max_tokens": 100,
  "presence_penalty": 1.5,
  "chat_template_kwargs": {"enable_thinking": false}
}'
```


## (Optional) upload results to SecOPERA plateform 

If you need to upload the assessment/hardening results to the Secopera platform, please set the needed ENV variables first in script set_env_vars.sh then execute it:

```
./set_env_vars.sh
```



## License ⚖️

This package is distributed under the Apache 2.0 license. All dependencies have their own license. 
In particular, `Openai` relies on OPENAI proprietary modules.
