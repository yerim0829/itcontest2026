from dotenv import load_dotenv
load_dotenv()

import json
from openai import OpenAI

client = OpenAI()


def diagnose_nutrition(carb_now, protein_now, fat_now, carb_target, protein_target, fat_target):
    prompt = (
        "당신은 영양 분석 어시스턴트입니다. 아래 데이터를 보고 각 영양소의 상태를 진단하세요.\n\n"
        "[목표량]\n"
        "탄수화물: " + str(carb_target) + "g\n"
        "단백질: " + str(protein_target) + "g\n"
        "지방: " + str(fat_target) + "g\n\n"
        "[현재 섭취량]\n"
        "탄수화물: " + str(carb_now) + "g\n"
        "단백질: " + str(protein_now) + "g\n"
        "지방: " + str(fat_now) + "g\n\n"
        "판정 기준: 달성률이 90% 미만이면 부족, 90~110%면 적정, 110% 초과면 과잉입니다.\n"
        "아래 JSON 형식으로만 답하세요. 설명 없이 JSON만 출력하세요.\n"
        '{"탄수화물": {"현재": 숫자, "목표": 숫자, "달성률": 숫자, "상태": "부족 또는 적정 또는 과잉"}, '
        '"단백질": {"현재": 숫자, "목표": 숫자, "달성률": 숫자, "상태": "부족 또는 적정 또는 과잉"}, '
        '"지방": {"현재": 숫자, "목표": 숫자, "달성률": 숫자, "상태": "부족 또는 적정 또는 과잉"}, '
        '"부족_영양소_리스트": ["부족한 영양소 이름만 배열로, 없으면 빈 배열"], '
        '"진단_메시지": "1~2문장 자연어 요약"}'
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
    result = diagnose_nutrition(
        carb_now=216, protein_now=21, fat_now=59,
        carb_target=300, protein_target=55, fat_target=65
    )
    print("진단 결과:", result)