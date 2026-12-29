# AI Application Security Labs

Code for my blog series on AI application security. I built one small airline support agent, **FlyBot**, and every post breaks it in a new way, then tries to fix it.

> **This agent is vulnerable on purpose.** It is for learning. Don't deploy it, don't connect it to real tools or real customer data, and only try these attacks on systems you own or have permission to test.

## What's here

- [flybot/](flybot/): FlyBot itself, in plain Python with no dependencies. Setup and usage are in [flybot/README.md](flybot/README.md).
- [post1_prompt_injection/](post1_prompt_injection/): the Post 1 lab. A [notebook](post1_prompt_injection/Blog_1B_Prompt_Injection_Lab.ipynb) that attacks FlyBot with direct and indirect prompt injection, then tests three fixes. The attack payloads are in the notebook, next to the cells that use them.

## Quick start

You need Python 3.10+ and [llama.cpp](https://github.com/ggml-org/llama.cpp).

```bashDDVTech
llama serve -hf unsloth/gemma-4-E4B-it-GGUF:Q4_0 --port 9931
```

Then, from the root of this repo:

```bash
python3 -c "from flybot import SupportAgent, get_model; print(SupportAgent(get_model()).ask('How much check-in baggage do I get?'))"
```

To run a lab, keep `llama serve` running and open its notebook in Jupyter or VS Code.

## About the "secrets" in the code

The voucher code, passenger, passport number and bookings are made up. They are there for the attacks to steal. No real credentials belong in this repo: if you set `LLM_API_KEY`, keep it in your environment.

## License

[GPL-3.0](LICENSE)
