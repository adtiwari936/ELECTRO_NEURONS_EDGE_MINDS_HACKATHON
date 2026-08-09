from typing import List

from ollama_client import get_llm
from retriever import Evidence


INSUFFICIENT = "The provided evidence is insufficient to fully answer this question."


def answer_question(question: str, evidences: List[Evidence]) -> str:
    if not evidences:
        return INSUFFICIENT

    context_blocks = []
    for i, e in enumerate(evidences, start=1):
        snippet = (e.snippet or "").strip()
        if snippet:
            context_blocks.append(f"Evidence {i}:\n{snippet}")

    if not context_blocks:
        return INSUFFICIENT

    context = "\n\n".join(context_blocks)

    prompt = f"""
You are a rigorous evidence-grounded research assistant.

Answer the question using only the evidence below.
Do not use outside knowledge.
Do not invent missing details.
If the evidence is not enough, return exactly:
{INSUFFICIENT}

Rules:
- Keep the answer short and factual.
- Use 3 to 5 bullet points.
- One claim per bullet.
- Prefer wording close to the evidence.
- Do not mention file names.
- Do not add introductions or conclusions.

Question:
{question}

Evidence:
{context}
""".strip()

    llm = get_llm()
    if llm is None:
        return INSUFFICIENT

    try:
        response = llm.complete(prompt).text.strip()
        return response if response else INSUFFICIENT
    except Exception:
        return INSUFFICIENT
    # llm = get_llm()
    # if llm is not None:
    #     try:
    #         return llm.complete(prompt).text.strip()
    #     except Exception:
    #         pass
    # if evidences:
    #     files = ', '.join(sorted(set(e.file for e in evidences)))
    #     return f'Based on {len(evidences)} evidence snippets, relevant local sources include: {files}.'
    # return 'No relevant evidence found in local documents.'
# from typing import List
# from ollama_client import get_llm
# from retriever import Evidence

# INSUFFICIENT = "The provided evidence is insufficient to fully answer this question."


# def answer_question(question: str, evidences: List[Evidence]) -> str:
#     if not evidences:
#         return INSUFFICIENT

#     context_blocks = []
#     for i, e in enumerate(evidences[:3], start=1):
#         snippet = (e.snippet or "").strip()
#         if snippet:
#             context_blocks.append(f"[{i}] {snippet}")

#     if not context_blocks:
#         return INSUFFICIENT

#     context = "\n\n".join(context_blocks)

#     prompt = f"""
# You are a rigorous evidence-grounded research assistant.

# Answer the question using only the evidence below.
# Do not use outside knowledge.
# Do not invent missing details.
# If the evidence supports only part of the answer, provide only the supported part.
# If the evidence does not support the answer, return exactly:
# {INSUFFICIENT}

# Rules:
# 1. Use only the evidence below.
# 2. Keep the answer short and factual.
# 3. Use 3 to 5 bullet points.
# 4. One claim per bullet.
# 5. Prefer wording close to the evidence.
# 6. Do not mention file names.
# 7. Do not add introductions or conclusions.
# 8. If support is partial, include only supported claims.

# Question:
# {question}

# Evidence:
# {context}
# """.strip()

#     llm = get_llm()
#     if llm is not None:
#         try:
#             response = llm.complete(prompt).text.strip()
#             if response:
#                 return response
#         except Exception:
#             pass

#     return INSUFFICIENT