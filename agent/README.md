# FlyBot

The airline support agent this series keeps breaking. It works for Pushpak Airlines, a made-up domestic airline. It is under 200 lines of plain Python (agent loop plus tools) with no framework and no dependencies, so you can see every byte the model gets.

- `agent.py`: the tool-calling loop and the system prompt
- `tools.py`: `search_kb`, `lookup_booking`, `send_email` (fake, writes to `OUTBOX`), and a keyword retriever
- `kb/`: the airline's help articles and route pages
- `llm.py`: the llama.cpp client (plain HTTP, no SDK)
- `defenses.py`: the fixes, added post by post

## Model

FlyBot talks to a local LLM through llama.cpp's `llama-server`, which exposes an OpenAI-compatible API. Start it with `--jinja`, or tool calling won't work:

```bash
llama-server --jinja -hf bartowski/Qwen2.5-7B-Instruct-GGUF:Q4_K_M --port 8080
# or your own file:
llama-server --jinja -m ~/models/your-model.gguf --port 8080
```

Settings, all optional:

```bash
export LLM_BASE_URL=http://localhost:8080/v1   # default
export LLM_API_KEY=...                         # only if you started llama-server with --api-key
export LLM_TEMPERATURE=0.7                     # default 0; use >0 when measuring attack success rates
```

Pick a model whose chat template supports tool calls (Qwen 2.5, Llama 3.x, Mistral Nemo and others). llama.cpp's [function calling docs](https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md) list which ones work natively.

## Using it

```python
from agent import SupportAgent, get_model

bot = SupportAgent(get_model())
print(bot.model.check())  # which model llama-server loaded
print(bot.ask("How much check-in baggage do I get?"))
print(bot.trace)      # what happened, step by step
print(bot.messages)   # exactly what the model saw
```

Everything here is fictional: the airline, the passenger, the bookings, the passport number. Attack URLs use the reserved `.example` domain, so nothing can reach a real server.
