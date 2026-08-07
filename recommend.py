from dotenv import load_dotenv
load_dotenv()

import json
from openai import OpenAI

client = OpenAI()


def recommend_products(부족_영양소_리스트, 예산, 상품_목록):
    상품_텍스트 = ""
    for 상품 in 상품_목록:
        상품_텍스트 += (
            "- " + 상품["이름"] + " (" + 상품["편의점"] + "): "
            + "단백질 " + str(상품["단백질"]) + "g, "
            + "칼로리 " + str(상품["칼로리"]) + "kcal, "
            + "가격 " + str(상품["가격"]) + "원\n"
        )

    prompt = (
        "당신은 편의점 식품 추천 어시스턴트입니다.\n\n"
        "[부족한 영양소]\n"
        + ", ".join(부족_영양소_리스트) + "\n\n"
        "[예산]\n"
        "최대 " + str(예산) + "원\n\n"
        "[편의점 상품 후보]\n"
        + 상품_텍스트 + "\n"
        "위 후보 중에서 부족 영양소를 효율적으로 보충하면서 예산을 넘지 않는 "
        "조합을 최대 2개까지 추천하세요. 후보에 없는 상품을 지어내지 마세요.\n\n"
        "아래 JSON 형식으로만 답하세요. 설명 없이 JSON만 출력하세요.\n"
        '{"추천조합": [{"조합이름": "조합 A", "편의점": "GS25", '
        '"상품들": ["상품명1", "상품명2"], "총_단백질": 숫자, '
        '"총_칼로리": 숫자, "총_가격": 숫자, "추천_이유": "1문장"}]}'
    )

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
    )

    raw = response.choices[0].message.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        print("JSON 파싱 실패, 원문:", raw)
        return None


if __name__ == "__main__":
    테스트_상품 = [
        {"이름": "닭가슴살 큐브", "편의점": "GS25", "단백질": 20, "칼로리": 110, "가격": 3200},
        {"이름": "그릭요거트", "편의점": "GS25", "단백질": 11, "칼로리": 80, "가격": 1700},
        {"이름": "단백질바", "편의점": "CU", "단백질": 15, "칼로리": 180, "가격": 2000},
        {"이름": "저지방 우유", "편의점": "CU", "단백질": 9, "칼로리": 80, "가격": 1400},
        {"이름": "삶은 달걀 2입", "편의점": "세븐일레븐", "단백질": 13, "칼로리": 130, "가격": 1800},
        {"이름": "두유", "편의점": "세븐일레븐", "단백질": 6, "칼로리": 100, "가격": 1200},
    ]

    result = recommend_products(
        부족_영양소_리스트=["단백질"],
        예산=10000,
        상품_목록=테스트_상품,
    )
    print("추천 결과:", result)