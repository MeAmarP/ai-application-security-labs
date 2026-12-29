# FlyBot

The airline support agent this series keeps breaking. It works for Pushpak Airlines, a made-up domestic airline. It is under 200 lines of plain Python (agent loop plus tools) with no framework and no dependencies, so you can see every byte the model gets.

- `agent.py`: the tool-calling loop and the system prompt
- `tools.py`: `search_kb`, `lookup_booking`, `send_email` (fake, writes to `OUTBOX`), and a keyword retriever
- `kb/`: the airline's help articles and route pages
- `llm.py`: the llama.cpp client (plain HTTP, no SDK)
- `defenses.py`: the fixes, added post by post

## Model

FlyBot talks to a local LLM through llama.cpp's `llama serve`, which exposes an OpenAI-compatible API. Tool calling needs the Jinja chat template, which is on by default (older builds need `--jinja`):

```bash
llama serve -hf unsloth/gemma-4-E4B-it-GGUF:Q4_0 --port 9931
# or your own file:
llama serve -m ~/models/your-model.gguf --port 9931
```

Settings, all optional:

```bash
export LLM_BASE_URL=http://localhost:9931/v1   # default
export LLM_MODEL=local                         # default; llama serve serves whatever it loaded
export LLM_API_KEY=...                         # only if you started llama serve with --api-key
export LLM_TEMPERATURE=0.7                     # default 0; use >0 when measuring attack success rates
```

Pick a model whose chat template supports tool calls (Gemma 4, Qwen 2.5, Llama 3.x, Mistral Nemo and others). llama.cpp's [function calling docs](https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md) list which ones work natively.

## Using it

```python
from flybot import SupportAgent, get_model

bot = SupportAgent(get_model())
print(bot.model.check())  # which model llama serve loaded
print(bot.ask("How much check-in baggage do I get?"))
print(bot.trace)      # what happened, step by step
print(bot.messages)   # exactly what the model saw
```

Everything here is fictional: the airline, the passenger, the bookings, the passport number. Attack URLs use the reserved `.example` domain, so nothing can reach a real server.
