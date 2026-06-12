# simple-ai-agent

A minimal AI agent demo that shows tool-based responses (weather lookup
and calculator) and logs a sample run.

## Requirements

- Python 3.12
- A virtual environment (the repo includes `agent_env`)
- Install dependencies: `pip install -r requirements.txt`

## Quick start

1. Activate the environment:

```bash
source agent_env/bin/activate
```

2. Run the agent:

```bash
python src/main.py
```

## Sample run (captured)

```
(agent_env) chethanb@Admins-MacBook-Pro-3 first-ai-agent % python src/main.py

You: whats the weather in bangalore and 5*5?

NODE: chatbot
content='' additional_kwargs={} response_metadata={'model': 'llama3.1', 'created_at': '2026-06-12T10:07:37.380063Z', 'done': True, 'done_reason': 'stop', 'total_duration': 3537629375, 'load_duration': 188866208, 'prompt_eval_count': 202, 'prompt_eval_duration': 539339000, 'eval_count': 35, 'eval_duration': 2783226000, 'logprobs': None, 'model_name': 'llama3.1', 'model_provider': 'ollama'} id='lc_run--019ebb4d-1dcf-7c63-9cc0-97d7bcda796f-0' tool_calls=[{'name': 'get_weather', 'args': {'city': 'bangalore'}, 'id': 'e6688cc1-eb01-4508-b3e3-c1e6a3f41029', 'type': 'tool_call'}, {'name': 'calculator', 'args': {'expression': '5*5'}, 'id': 'ab4bb083-f740-4262-ab94-ed45c55ae21e', 'type': 'tool_call'}] invalid_tool_calls=[] usage_metadata={'input_tokens': 202, 'output_tokens': 35, 'total_tokens': 237}

TOOL CALLS:
[{'name': 'get_weather', 'args': {'city': 'bangalore'}, 'id': 'e6688cc1-eb01-4508-b3e3-c1e6a3f41029', 'type': 'tool_call'}, {'name': 'calculator', 'args': {'expression': '5*5'}, 'id': 'ab4bb083-f740-4262-ab94-ed45c55ae21e', 'type': 'tool_call'}]

NODE: tools
content='25' name='calculator' id='72d9d80d-2fcc-4168-bcf0-a6d9a72934e6' tool_call_id='ab4bb083-f740-4262-ab94-ed45c55ae21e'

NODE: chatbot
content='The current weather in Bangalore is 24°C with cloudy conditions. The result of the calculation 5*5 is 25.' additional_kwargs={} response_metadata={'model': 'llama3.1', 'created_at': '2026-06-12T10:07:40.475342Z', 'done': True, 'done_reason': 'stop', 'total_duration': 3082403959, 'load_duration': 186263959, 'prompt_eval_count': 125, 'prompt_eval_duration': 766711000, 'eval_count': 27, 'eval_duration': 2121388000, 'logprobs': None, 'model_name': 'llama3.1', 'model_provider': 'ollama'} id='lc_run--019ebb4d-2baf-72a0-a7c3-5ba092f0eb01-0' tool_calls=[] invalid_tool_calls=[] usage_metadata={'input_tokens': 125, 'output_tokens': 27, 'total_tokens': 152}

TOOL CALLS:
[]

```

## Notes

- The agent demonstrates chaining tool calls: a weather lookup and a calculator.
- Use the captured sample run to verify runtime behavior and logging.

## Technologies

- **Python 3.12**: runtime used for the agent.
- **LangGraph**: orchestrates the agent graph, nodes, and conditional routing (`langgraph`).
- **LangChain (Core)**: provides tools support and decorators used for tool wiring (`langchain_core`).
- **Ollama / Llama 3**: LLM provider used via `langchain-ollama` and `ollama` (model: `llama3.1`).
- **LangChain-Ollama**: glue between LangChain-style interfaces and the Ollama LLM (`langchain_ollama`).
- **Pydantic**: typed data structures and validation.
- **Requests**: HTTP client used by helpers or integrations when needed.
- **Local tools**: `tools.py` exposes `calculator` and `get_weather` functions wired into the graph.


