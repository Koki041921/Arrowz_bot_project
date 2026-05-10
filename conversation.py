# 会話状態の管理

# 会話ステップの定義
STEPS = {
    0: "age",      # 年齢または学年
    1: "sport",    # 競技
    2: "goal",     # 目的
    3: "concern",  # 悩み
    4: "injury",   # 痛み・ケガの有無
    5: "advice"    # 提案
}

# ユーザーごとの会話状態を保存する辞書
user_states = {}

def get_user_state(user_id):
    """
    ユーザーの状態を取得（なければ初期化）
    """
    if user_id not in user_states:
        user_states[user_id] = {
            "step": 0,
            "data": {
                "age": "",
                "sport": "",
                "goal": "",
                "concern": "",
                "injury": ""
            }
        }
    return user_states[user_id]

def update_user_data(user_id, key, value):
    """
    ユーザーのデータを更新
    """
    state = get_user_state(user_id)
    state["data"][key] = value

def next_step(user_id):
    """
    次のステップに進む
    """
    state = get_user_state(user_id)
    state["step"] += 1

def reset_conversation(user_id):
    """
    会話をリセット
    """
    if user_id in user_states:
        del user_states[user_id]

def get_current_question(user_id):
    """
    現在の質問を取得
    """
    state = get_user_state(user_id)
    step = state["step"]
    questions = {
        0: "こんにちは！アローズジムのトレーニング提案ボットです。まず、あなたの年齢または学年を教えてください。",
        1: "次に、取り組んでいる競技を教えてください。",
        2: "トレーニングの目的は何ですか？（例: 体力向上、競技力アップなど）",
        3: "現在の悩みや課題を教えてください。",
        4: "痛みやケガはありますか？（ある場合は詳しく）"
    }
    return questions.get(step, "情報が揃いました。トレーニング提案を準備します。")

def is_complete(user_id):
    """
    ヒアリングが完了したかチェック
    """
    state = get_user_state(user_id)
    return state["step"] >= 5

def get_user_data(user_id):
    """
    ユーザーのデータを取得
    """
    state = get_user_state(user_id)
    return state["data"]