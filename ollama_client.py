import os
import requests


class OllamaLLM:
    def __init__(self, model_name: str, host: str):
        self.model_name = model_name
        self.host = host.rstrip("/")
        self.api_url = f"{self.host}/api/generate"

    def complete(self, prompt: str):
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_ctx": 1024,
                "num_gpu": 1,
                "use_mmap": True
            }
        }

        response = requests.post(self.api_url, json=payload, timeout=120)
        response.raise_for_status()

        data = response.json()
        text = data.get("response", "")

        class Response:
            def __init__(self, text: str):
                self.text = text

        return Response(str(text).strip())


def get_llm():
    model_name = os.getenv("MODEL_NAME", "llama3.2:1b")
    host = os.getenv("OLLAMA_URL", "http://172.17.0.1:11434")

    try:
        return OllamaLLM(model_name=model_name, host=host)
    except Exception:
        return None

