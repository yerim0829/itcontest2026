from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI

client = OpenAI()


def generate_comment(result):
    prompt = (
        "당신은 친근한 영양 코치입니다. 아래 오늘 하루 식단 진단 결과를 보고 "
        "2~3문장짜리 짧은 코멘트를 작성하세요.\n\n"
        "[진단 결과]\n"
        + result["진단_메시지"] + "\n"
        "부족한 영양소: " + ", ".join(result["부족_영양소_리스트"]) + "\n\n"
        "[작성 규칙]\n"
        "- 부드러운 존댓말, 친구 같은 톤\n"
        "- 잘한 점이 있으면 먼저 언급, 그다음 개선 포인트 1가지\n"
        "- 숫자 나열 금지, 자연스러운 문장으로\n"
        "- 이모지 1개 정도 허용\n"
        "- 총 2~3문장, 80자 내외\n\n"
        "텍스트 한 문단만 반환하세요. JSON이나 따옴표 없이 그냥 문장으로 답하세요."
    )

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    test_result = {
        "부족_영양소_리스트": ["탄수화물", "단백질"],
        "진단_메시지": "현재 탄수화물과 단백질 섭취가 부족합니다. 적정 수준을 목표로 섭취량을 늘릴 필요가 있습니다.",
    }

    comment = generate_comment(test_result)
    print("오늘의 한마디:", comment)