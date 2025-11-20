# eval/run_eval.py
import json
from backend.app.services.llm import chat

def score_answer(answer: str, expected_keywords: list[str]) -> float:
    hits = sum(1 for k in expected_keywords if k.lower() in answer.lower())
    return hits / max(1, len(expected_keywords))

def main():
    with open("eval/datasets/qa.jsonl","r",encoding="utf-8") as fh:
        lines = [json.loads(l) for l in fh]
    scores = []
    for item in lines:
        messages = [{"role":"user","content":item["question"]}]
        ans = asyncio.run(chat(messages))
        scores.append(score_answer(ans, item["keywords"]))
    print(f"Avg score: {sum(scores)/len(scores):.2f}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(asyncio.to_thread(main))
