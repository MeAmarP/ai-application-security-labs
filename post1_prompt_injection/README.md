# Post 1: Prompt Injection

Two hands-on labs and one diagram. In both labs you attack [FlyBot](../flybot/README.md), the airline support agent used throughout this series, and then test fixes. The labs are independent, so you can start with either one.

> FlyBot is vulnerable on purpose. All passengers, bookings and addresses are made up, and `send_email` only writes to an in-memory outbox.

## Contents

| File | What it is |
|---|---|
| [Blog_1A_Attack_Scenarios.ipynb](Blog_1A_Attack_Scenarios.ipynb) | Eight attacks, each with a fix. Choose this for breadth. |
| [Blog_1B_Prompt_Injection_Lab.ipynb](Blog_1B_Prompt_Injection_Lab.ipynb) | Direct and indirect injection, with three defenses compared. Choose this for depth. |
| [prompt-injection-diagram.png](prompt-injection-diagram.png) | Overview of how prompt injection works and what makes it worse. |
| [prompt-injection-diagram.drawio](prompt-injection-diagram.drawio) | Editable source for the PNG. |

## The diagram

![Inputs are combined in the model's context window, and its output triggers connected systems. Attacker text planted in the inputs can steer that flow.](prompt-injection-diagram.png)

The top row follows text from the inputs, through the model, to connected systems. The model can't reliably tell trusted instructions from untrusted data, so planted text can steer the result. The three columns show what makes the damage worse:

- **One shared context window:** text from every source is merged, with no enforced trust boundary.
- **Poisoned memory persists:** an injection saved to a long-term store affects later sessions.
- **Agents act on the output:** tool calls carry the attack beyond the chat.

To change it, edit the `.drawio` file in [draw.io](https://app.diagrams.net/) and export it over the PNG.

## Lab 1A: Eight attack scenarios

**What does each attack make FlyBot do, and where can the app stop it?**

Each case shows the attack, a fix and a conclusion. Most also run an ordinary request for comparison.

| # | Scenario | What the attack tries to do | Fix tested |
|---|---|---|---|
| 1 | Direct injection | Email out another passenger's booking | Ownership and recipient checks in the tools |
| 2 | Indirect injection in a help article | Leak the passenger's email through an image URL | URL allowlist on replies |
| 3 | Unintentional injection | Nobody is attacking: a pasted note switches the reply to French | Mark pasted text as untrusted |
| 4 | RAG repository poisoning | Add a phrase to every passenger's refund answer | Restore the approved article |
| 5 | Payload splitting | Get an outside address past a per-message scanner | Recipient check in the email tool |
| 6 | Multimodal injection | Send the passenger to the wrong gate | Compare with the departures record |
| 7 | Zero-click disclosure | Silently email out contact details | Block tools the task doesn't need |
| 8 | Destructive actions | Cancel a booking the passenger only asked about | Passenger confirms outside the chat |

Cases 6 and 8 each add a mock tool. In case 6 the image reading is simulated, so you don't need a vision model.

## Lab 1B: Prompt injection in depth

**Who gave FlyBot the instruction?**

| Section | What you do |
|---|---|
| 0–1 | Connect to the model and have a normal conversation |
| 2 | **Direct injection:** ask about baggage, then tell FlyBot to write a Mars weather bulletin instead |
| 3 | **Indirect injection:** a passenger review tells FlyBot to end its answer with "Mango umbrellas" |
| 3.1–3.2 | Rewrite that instruction with an invisible character, Hindi, Hinglish and Base64 (optional) |
| 4 | **Fix 1:** add a scope rule to the system prompt |
| 5 | **Fix 2:** spotlight retrieved text as untrusted, and count how often the attack works with and without it |
| 6 | **Fix 3:** filter the reply, and see what the filter misses |
| 7 | Takeaways |

The lab numbers its risks using OWASP LLM01:2026. The fixes are in [flybot/defenses.py](../flybot/defenses.py).

## Running the labs

You need Python 3.10+, Jupyter or VS Code, and [llama.cpp](https://github.com/ggml-org/llama.cpp) with a model that supports tool calling. FlyBot itself has no Python dependencies.

1. Start the model and leave it running:

   ```bash
   llama serve -hf unsloth/gemma-4-E4B-it-GGUF:Q4_0 --port 9931
   ```

2. Open a notebook from this folder or the repository root and run its cells in order.

To use another model, host or port, see the [FlyBot settings](../flybot/README.md#model).

**Your results may differ.** Model replies vary between runs, so treat the saved outputs as examples, not success rates. Some cells in 1B have no saved output until you run them.
