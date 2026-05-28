# アローズジム トレーニング提案チャットボット

LINEで動くアローズジムのトレーニング提案チャットボットの最小プロトタイプです。

## 機能

- LINE Messaging APIのWebhookを受け取る
- ユーザーからのメッセージに返信する
- 年齢 → 競技 → 目的 → 悩み → 痛み・ケガの有無 の順にヒアリング
- 情報がそろったら、簡易トレーニング提案を返す
- 「リセット」「最初から」で会話をやり直せる

## セットアップ

1. Python 3.8以上をインストール

2. 依存関係をインストール:
   ```
   pip install -r requirements.txt
   ```

3. `.env.example` をコピーして `.env` を作成し、環境変数を設定:
   ```
   LINE_CHANNEL_ACCESS_TOKEN=your_token
   LINE_CHANNEL_SECRET=your_secret
   OPENAI_API_KEY=your_api_key
   OPENAI_MODEL=gpt-3.5-turbo
   ```

4. LINE Developers Console でチャンネルを作成し、Webhook URL を設定（例: https://your-domain.com/callback）

5. サーバーを起動:
   ```
   python main.py
   ```

## ファイル構成

- `main.py`: FastAPI本体・LINE Webhook
- `conversation.py`: 会話状態の管理
- `training_advice.py`: 年齢別テンプレートと提案ロジック
- `prompts.py`: システムプロンプト管理
- `llm.py`: OpenAI API呼び出し
- `.env.example`: 環境変数サンプル
- `requirements.txt`: 依存関係
- `README.md`: このファイル

## 注意点

- 医療的な診断はしません
- 痛みやケガがある場合は注意喚起を優先
- アローズジムの特徴（スポーツ科学、測定、個別性）を自然に取り入れます

## LLM provider

OpenAI を使う場合:

```
LLM_PROVIDER=openai
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-3.5-turbo
```

Ollama の `gemma3:12b` を使う場合:

```
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma3:12b
OLLAMA_TIMEOUT=120
```

事前に Ollama を起動し、モデルを用意してください。

```
ollama pull gemma3:12b
ollama run gemma3:12b
```
