# Week 03: LLM calls, prompts, and structured results

Use an LLM for a bounded task and validate its result. Before this week, watch Andrej Karpathy’s *Deep Dive into LLMs like ChatGPT*; Session 05 starts from its ideas and turns them into code.

| Material | What you’ll do |
|---|---|
| [Session 05 — Talking to an LLM from Python](session-05.md) | Count tokens, send a raw HTTP request and read its JSON, move to the SDK, send a conversation, handle finish reasons and errors, and switch providers. |
| [Session 05 diagrams](diagrams/README.md) | Hand-drawn diagrams for each step, with editable Excalidraw sources for drawing on in class. |
| [Session 05 demo notebook and setup](code/README.md) | Install the SDKs, add your keys to `.env`, and run every example yourself. |
| Session 06 — Structured output behind FastAPI | Extract `{title, topic, action_items}` from a note into a validated response. Draft in preparation. |
| [Theory notes](notes.md) · [Practice and assignment](practice.md) | Drafts for instructor review. |

Session 05 uses the OpenAI SDK with the OpenAI-compatible Chat Completions format, and compares it with Anthropic’s Messages API. Every call costs tokens, so keep experiments small and keep your keys out of Git.
