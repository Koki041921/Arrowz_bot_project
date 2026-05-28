import os

import openai
import requests


def get_training_advice(prompt):
    """
    LLM API を使用してトレーニング提案を取得する関数。

    .env の LLM_PROVIDER で openai / ollama を切り替えます。
    """
    provider = os.getenv("LLM_PROVIDER", "openai").lower()

    if provider == "ollama":
        return _get_training_advice_from_ollama(prompt)

    if provider == "openai":
        return _get_training_advice_from_openai(prompt)

    return "LLM_PROVIDER は openai または ollama を指定してください。"


def _get_training_advice_from_openai(prompt):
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
        return f"OpenAIでエラーが発生しました: {str(e)}"


def _get_training_advice_from_ollama(prompt):
    model = os.getenv("OLLAMA_MODEL", "gemma3:4b")
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    timeout = int(os.getenv("OLLAMA_TIMEOUT", "120"))

    try:
        response = requests.post(
            f"{base_url.rstrip('/')}/api/chat",
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": "トレーニング提案をお願いします。"}
                ],
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 500
                }
            },
            timeout=timeout
        )
        response.raise_for_status()
        data = response.json()
        return data["message"]["content"].strip()
    except requests.exceptions.ConnectionError:
        return "Ollamaに接続できません。Ollamaを起動し、gemma3:12b が利用できるか確認してください。"
    except requests.exceptions.Timeout:
        return "Ollamaからの応答がタイムアウトしました。OLLAMA_TIMEOUTを長めに設定してください。"
    except Exception as e:
        return f"Ollamaでエラーが発生しました: {str(e)}"
