import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

PROVIDERS = {
    "gemini": (
        "https://generativelanguage.googleapis.com/v1beta/openai/",
        "GEMINI_API_KEY",
        "gemini-3.8-flash"
    ),
    "groq": (
        "https://api.groq.com/openai/v1",
        "GROQ_API_KEY",
        "openai/gpt-oss-20b"
    ),
    "ollama": (
        "http://localhost:11434/v1/",
        None,
        "llama3.2"
    ),
}


def get_client(provider: str | None = None) -> tuple[OpenAI, str]:
    provider = provider or os.getenv("LLM_PROVIDER", "gemini")

    base_url, key_var, model = PROVIDERS[provider]

    api_key = os.environ[key_var] if key_var else "ollama"

    client = OpenAI(
        base_url=base_url,
        api_key=api_key,
        timeout=60,
        max_retries=3
    )

    return client, model


def chat(prompt: str, provider: str | None = None) -> str:
    client, model = get_client(provider)

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    print(chat("Say hello in Egyptian Arabic and English."))
