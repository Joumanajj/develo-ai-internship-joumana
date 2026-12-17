
import llm


def mock_openai(monkeypatch):
    captured = {}

    class FakeOpenAI:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(llm, "OpenAI", FakeOpenAI)
    return captured


def test_gemini_configuration(monkeypatch):
    captured = mock_openai(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "test-gemini-key")

    client, model = llm.get_client("gemini")

    assert captured["base_url"] == (
        "https://generativelanguage.googleapis.com/v1beta/openai/"
    )
    assert captured["api_key"] == "test-gemini-key"
    assert model == "gemini-3.8-flash"


def test_groq_configuration(monkeypatch):
    captured = mock_openai(monkeypatch)
    monkeypatch.setenv("GROQ_API_KEY", "test-groq-key")

    client, model = llm.get_client("groq")

    assert captured["base_url"] == "https://api.groq.com/openai/v1"
    assert captured["api_key"] == "test-groq-key"
    assert model == "openai/gpt-oss-20b"


def test_ollama_configuration(monkeypatch):
    captured = mock_openai(monkeypatch)

    client, model = llm.get_client("ollama")

    assert captured["base_url"] == "http://localhost:11434/v1/"
    assert captured["api_key"] == "ollama"
    assert model == "llama3.2"


def test_default_provider_is_gemini(monkeypatch):
    captured = mock_openai(monkeypatch)
    monkeypatch.delenv("LLM_PROVIDER", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "test-gemini-key")

    client, model = llm.get_client()

    assert captured["base_url"] == (
        "https://generativelanguage.googleapis.com/v1beta/openai/"
    )
    assert model == "gemini-3.8-flash"


def test_chat_returns_response_and_sends_prompt(monkeypatch):
    captured = {}

    class FakeCompletions:
        def create(self, **kwargs):
            captured.update(kwargs)

            class Message:
                content = "Hello from the test!"

            class Choice:
                message = Message()

            class Response:
                choices = [Choice()]

            return Response()

    class FakeClient:
        chat = type(
            "Chat",
            (),
            {"completions": FakeCompletions()},
        )()

    monkeypatch.setattr(
        llm,
        "get_client",
        lambda provider=None: (FakeClient(), "test-model"),
    )

    result = llm.chat("Say hello", provider="gemini")

    assert result == "Hello from the test!"
    assert captured["model"] == "test-model"
    assert captured["messages"] == [
        {"role": "user", "content": "Say hello"}
    ]
