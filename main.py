from fastapi import FastAPI, Request, HTTPException
import hashlib
import hmac
import base64
import json
import os
import requests
from dotenv import load_dotenv
from conversation import get_user_state, update_user_data, next_step, reset_conversation, get_current_question, is_complete, get_user_data
from training_advice import generate_advice_prompt
from llm import get_training_advice

# 環境変数を読み込む
load_dotenv()

app = FastAPI()

# LINE API の設定
LINE_CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")
LINE_API_URL = "https://api.line.me/v2/bot/message/reply"

def verify_signature(request_body, signature):
    """
    LINE の署名を検証
    """
    hash = hmac.new(LINE_CHANNEL_SECRET.encode('utf-8'), request_body, hashlib.sha256).digest()
    expected_signature = base64.b64encode(hash).decode('utf-8')
    return hmac.compare_digest(expected_signature, signature)

def reply_message(reply_token, message):
    """
    LINE にメッセージを返信
    """
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LINE_CHANNEL_ACCESS_TOKEN}"
    }
    data = {
        "replyToken": reply_token,
        "messages": [{"type": "text", "text": message}]
    }
    response = requests.post(LINE_API_URL, headers=headers, data=json.dumps(data))
    return response.status_code == 200

@app.post("/callback")
async def line_webhook(request: Request):
    """
    LINE Webhook エンドポイント
    """
    # 署名検証
    signature = request.headers.get("X-Line-Signature")
    body = await request.body()
    if not verify_signature(body, signature):
        raise HTTPException(status_code=400, detail="Invalid signature")

    # リクエストをパース
    data = json.loads(body.decode('utf-8'))

    for event in data.get("events", []):
        if event["type"] == "message" and event["message"]["type"] == "text":
            user_id = event["source"]["userId"]
            message_text = event["message"]["text"]
            reply_token = event["replyToken"]

            # リセットコマンドチェック
            if message_text in ["リセット", "最初から"]:
                reset_conversation(user_id)
                reply_message(reply_token, "会話をリセットしました。最初から始めましょう。\n" + get_current_question(user_id))
                continue

            # 会話状態を取得
            state = get_user_state(user_id)
            step = state["step"]

            # 現在のステップに応じてデータを更新
            if step == 0:
                update_user_data(user_id, "age", message_text)
            elif step == 1:
                update_user_data(user_id, "sport", message_text)
            elif step == 2:
                update_user_data(user_id, "goal", message_text)
            elif step == 3:
                update_user_data(user_id, "concern", message_text)
            elif step == 4:
                update_user_data(user_id, "injury", message_text)

            # 次のステップに進む
            next_step(user_id)

            # 完了チェック
            if is_complete(user_id):
                # トレーニング提案を取得
                user_data = get_user_data(user_id)
                prompt = generate_advice_prompt(
                    user_data["age"],
                    user_data["sport"],
                    user_data["goal"],
                    user_data["concern"],
                    user_data["injury"]
                )
                advice = get_training_advice(prompt)
                reply_message(reply_token, advice)
            else:
                # 次の質問
                question = get_current_question(user_id)
                reply_message(reply_token, question)

    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)