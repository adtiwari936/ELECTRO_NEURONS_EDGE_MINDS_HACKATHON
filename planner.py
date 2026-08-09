import json
from typing import List

from ollama_client import get_llm


def fallback_subquestions(topic: str, max_subquestions: int = 4) -> List[str]:
    questions = [
        f"What is {topic}?",
        f"What are the main ideas in {topic}?",
        f"What are the major features or contributions of {topic}?",
        f"What is the significance of {topic}?",
    ]
    return questions[:max_subquestions]


def plan_subquestions(topic: str, max_subquestions: int = 4) -> List[str]:
    prompt = f"""
Generate 3 to 4 short research sub-questions for the topic below.

Rules:
- Keep each question clear and simple.
- Make them useful for searching local text documents.
- Return only a JSON array of strings.

Topic:
{topic}
""".strip()

    llm = get_llm()
    if llm is None:
        return fallback_subquestions(topic, max_subquestions)

    try:
        response = llm.complete(prompt).text.strip()
        items = json.loads(response)

        if isinstance(items, list) and items:
            cleaned = [str(x).strip() for x in items if str(x).strip()]
            return cleaned[:max_subquestions]
    except Exception:
        pass

    return fallback_subquestions(topic, max_subquestions)