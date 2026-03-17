import openai
import json

from constants import OPENAI_API_KEY

client = openai.OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """Ты — профессиональный юрист.
Твоя задача — составить досудебную претензию на основе краткого сценария.
Выдавай ответ СТРОГО в формате JSON со следующими ключами:

prompt	header	beginning	body	demands	ending

- prompt: просто впиши промпт, который тебе дали (ничего в нем не меняй)
- header: название претензии (например: о возмещении ущерба, о возврате долга...)
- beginning: начало претензии (стандартная фраза, например: заключили договор, совершили сделку...)
- body: подробное описание ситуации
- demands: четкий список требований
- ending: что будет в результате неудовлетворения претензии.

Пиши официальным, строгим языком."""

def generate_claim(scenario: str) -> str:
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Создай претензию по сценарию: {scenario}"},
        ],
        response_format={"type": "json_object"},
    )
    return response.choices[0].message.content

with open("scenarios.txt", "r", encoding="utf-8") as f:
    scenarios = f.readlines()

with open("train.jsonl", "a", encoding="utf-8") as out_f:
    for i, sc in enumerate(scenarios):
        sc = sc.strip()
        result = generate_claim(sc)

        if result:
            json_obj = json.loads(result)
            out_f.write(json.dumps(json_obj, ensure_ascii=False) + "\n")
