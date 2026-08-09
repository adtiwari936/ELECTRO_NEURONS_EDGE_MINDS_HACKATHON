import os

try:
    from ollama import Client
except Exception:
    Client = None


class OllamaLLM:
    def __init__(self, model_name: str, host: str):
        self.model_name = model_name
        self.client = Client(host=host)

    def complete(self, prompt: str):
        result = self.client.generate(
            model=self.model_name,
            prompt=prompt
        )

        class Response:
            def __init__(self, text: str):
                self.text = text

        return Response(result.get("response", "").strip())


def get_llm():
    if Client is None:
        return None

    model_name = os.getenv("MODEL_NAME", "llama3.2:1b")
    host = os.getenv("OLLAMA_URL", "http://localhost:11434")

    try:
        return OllamaLLM(model_name=model_name, host=host)
    except Exception:
        return None

