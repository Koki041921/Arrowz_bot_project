# 年齢別テンプレートとトレーニング提案ロジック

from prompts import TRAINING_SYSTEM_PROMPT

# 年齢別テンプレート
AGE_TEMPLATES = {
    "child": "子供向け: 基礎体力向上、遊びながらトレーニング。スポーツ科学に基づいた測定で個別に指導。",
    "teen": "ティーン向け: 競技力向上、バランスの取れたトレーニング。個別性に重点を置いたアプローチ。",
    "adult": "成人向け: 効率的なトレーニング、日常生活への応用。測定データを活用した個別指導。",
    "senior": "シニア向け: 安全な運動、痛み予防。スポーツ科学に基づいた低負荷トレーニング。"
}

def get_age_category(age_str):
    """
    年齢文字列からカテゴリを判定
    """
    try:
        age = int(age_str)
        if age < 13:
            return "child"
        elif age < 20:
            return "teen"
        elif age < 65:
            return "adult"
        else:
            return "senior"
    except ValueError:
        # 学年などの場合、子供扱い
        return "child"

def generate_advice_prompt(age, sport, goal, concern, injury):
    """
    トレーニング提案用のプロンプトを生成
    """
    category = get_age_category(age)
    template = AGE_TEMPLATES.get(category, AGE_TEMPLATES["adult"])

    prompt = TRAINING_SYSTEM_PROMPT + f"""

年齢カテゴリ: {category}
テンプレート: {template}

ユーザー詳細:
- 年齢: {age}
- 競技: {sport}
- 目的: {goal}
- 悩み: {concern}
- 痛み・ケガ: {injury}

アローズジムの特徴（スポーツ科学、測定、個別性）を自然に取り入れてください。
痛みやケガがある場合は注意喚起を優先。
    """
    return prompt