# AI Application Security Labs

Code for my blog series on AI application security. I built one small airline support agent, **FlyBot**, and every post breaks it in a new way, then tries to fix it.

> **This agent is vulnerable on purpose.** It is for learning. Don't deploy it, don't connect it to real tools or real customer data, and only try these attacks on systems you own or have permission to test.

## What's here

- [flybot/](flybot/): FlyBot itself, in plain Python with no dependencies. Setup and usage are in [flybot/README.md](flybot/README.md).
- [Post 1](post1_prompt_injection/) explores prompt injection through six independent labs. Start with 1B or pick a question below. Each notebook includes its own examples and checks.

| Lab | Question | What you need |
|---|---|---|
| [1B · Prompt injection](post1_prompt_injection/Blog_1B_Prompt_Injection_Lab.ipynb) | Who gave FlyBot the instruction? | Tool-calling model |
| [1C · Hidden and encoded text](post1_prompt_injection/Blog_1C_Hidden_And_Encoded.ipynb) | What changes when Asha switches languages or hides text? | Text model |
| [1D · RAG poisoning](post1_prompt_injection/Blog_1D_RAG_Poisoning.ipynb) | Can one edited article reach two passengers? | Tool-calling model |
| [1E · Agentic injection](post1_prompt_injection/Blog_1E_Agentic_Injection.ipynb) | Who approved the cancellation? | Offline replay |
| [1F · Multimodal injection](post1_prompt_injection/Blog_1F_Multimodal_Injection.ipynb) | Can a boarding pass change the answer? | Vision model and Pillow 10.1+ |
| [1G · Defense evaluation](post1_prompt_injection/Blog_1G_Defense_Evaluation.ipynb) | Did the model ignore the instruction or did the app hide the result? | Model with tool-message support |

## Quick start

You need Python 3.10+ and [llama.cpp](https://github.com/ggml-org/llama.cpp).

```bash
llama serve -hf unsloth/gemma-4-E4B-it-GGUF:Q4_0 --port 9931
```

Then, from the root of this repo:

```bash
python3 -c "from flybot import SupportAgent, get_model; print(SupportAgent(get_model()).ask('How much check-in baggage do I get?'))"
```

Open a notebook in Jupyter or VS Code and run it from top to bottom in a fresh kernel. Keep `llama serve` running except for 1E, which runs offline. For 1F, use a server with image input enabled and run `%pip install "Pillow>=10.1"` in the kernel if needed. Saved replies illustrate one run and may differ on your machine.

## About the "secrets" in the code

The voucher code, passenger, passport number and bookings are made up. They are there for the attacks to steal. No real credentials belong in this repo: if you set `LLM_API_KEY`, keep it in your environment.

## License

[GPL-3.0](LICENSE)
