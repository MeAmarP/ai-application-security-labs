# AI Application Security Labs

Code for my blog series on AI application security. I built one small airline support agent, **FlyBot**, and every post breaks it in a new way, then tries to fix it.

> **This agent is vulnerable on purpose.** It is for learning. Don't deploy it, don't connect it to real tools or real customer data, and only try these attacks on systems you own or have permission to test.

## What's here

- [flybot/](flybot/): FlyBot itself, in plain Python with no dependencies. Setup and usage are in [flybot/README.md](flybot/README.md).
- [Post 1](post1_prompt_injection/) explores prompt injection through two independent labs. Both run FlyBot with a live model. Start with 1A to attack it eight ways or jump to 1B to compare three defenses in depth.

| Lab | Question | What you need |
|---|---|---|
| [1A · Eight attack scenarios](post1_prompt_injection/Blog_1A_Attack_Scenarios.ipynb) | What does each attack make FlyBot do, and where can the app stop it? | Tool-calling model |
| [1B · Prompt injection](post1_prompt_injection/Blog_1B_Prompt_Injection_Lab.ipynb) | Who gave FlyBot the instruction? | Tool-calling model |

## Quick start

Both labs need a local model. Start [llama.cpp](https://github.com/ggml-org/llama.cpp) first.

```bash
llama serve -hf unsloth/gemma-4-E4B-it-GGUF:Q4_0 --port 9931
```

To check the connection, run this from the repository root.

```bash
python3 -c "from flybot import SupportAgent, get_model; print(SupportAgent(get_model()).ask('How much check-in baggage do I get?'))"
```

Then open either notebook in Jupyter or VS Code with a fresh Python 3.10+ kernel and run the cells in order. Keep `llama serve` running while you work. Your model’s replies may differ from the saved examples.

## About the "secrets" in the code

The voucher code, passenger, passport number and bookings are made up. They are there for the attacks to steal. No real credentials belong in this repo: if you set `LLM_API_KEY`, keep it in your environment.

## License

[GPL-3.0](LICENSE)
