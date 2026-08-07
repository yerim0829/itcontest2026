from dotenv import load_dotenv
load_dotenv()

import os
import csv
import base64
import json
from openai import OpenAI

client = OpenAI()


def recognize_food(image_path):
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    b64_image = base64.b64encode(image_bytes).decode("utf-8")

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "이 사진 속 음식들을 한국 음식명으로 각각 나열해줘. "
                            "설명 없이 JSON 배열로만 답해줘. "
                            '예: ["흰쌀밥", "된장찌개", "계란말이"]'
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": "data:image/jpeg;base64," + b64_image},
                    },
                ],
            }
        ],
    )

    raw = response.choices[0].message.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        print("JSON 파싱 실패, 원문:", raw)
        return []


IMAGE_DIR = "images"
OUTPUT_CSV = "results.csv"

image_files = [f for f in os.listdir(IMAGE_DIR) if f.lower().endswith((".jpg", ".jpeg", ".png"))]

print("총", len(image_files), "개 사진 발견")

rows = []
for filename in image_files:
    path = os.path.join(IMAGE_DIR, filename)
    print("처리 중:", filename)
    result = recognize_food(path)
    rows.append({
        "파일명": filename,
        "인식결과": ", ".join(result),
        "정답": "",
        "정확한가": ""
    })

with open(OUTPUT_CSV, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("완료! results.csv 파일을 확인해줘.")