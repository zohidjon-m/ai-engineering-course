from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = "gpt-6.2-astra"
client = OpenAI(timeout=60.0)


class LLMError(Exception):
    """The model call didn't produce a usable answer."""


def ask(prompt: str, system: str | None = None, max_tokens: int = 16000) -> str:
    messages = []
    if system is not None:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=MODEL,
        max_completion_tokens=max_tokens,
        messages=messages,
    )

    choice = response.choices[0]
    if choice.message.refusal:
        raise LLMError(f"The model declined: {choice.message.refusal}")
    if choice.finish_reason != "stop":
        raise LLMError(f"The model stopped early: {choice.finish_reason}")

    return choice.message.content or ""


if __name__ == "__main__":
    print(ask("Say hello to a new programming student in one short sentence."))
