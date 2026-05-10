import openai
import os


def get_training_advice(prompt):
    """
    OpenAI API を使用してトレーニング提案を取得する関数
    """
    model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "OpenAI APIキーが設定されていません。OPENAI_API_KEYを確認してください。"

    client = openai.OpenAI(api_key=api_key)

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": "トレーニング提案をお願いします。"}
            ],
            max_tokens=500,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"エラーが発生しました: {str(e)}"