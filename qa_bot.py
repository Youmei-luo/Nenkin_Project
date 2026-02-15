from openai import OpenAI
import numpy as np

client = OpenAI()

# KB読み込み
chunks = []
with open("kb.txt", encoding="utf-8") as f:
    data = f.read().split("\n\n")
    chunks = [c for c in data if len(c) > 20]


def ask(question):

    context = "\n".join(chunks[:20])  # 簡易版（まず動かす）

    prompt = f"""
あなたは年金制度の専門家です。
以下の資料だけを根拠に回答してください。
推測は禁止。

[資料]
{context}

[質問]
{question}

簡潔に答えてください。
"""

    res = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    print(res.output[0].content[0].text)


while True:
    q = input("質問: ")
    ask(q)
