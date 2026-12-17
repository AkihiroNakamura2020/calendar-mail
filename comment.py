
# comment.py：今日の予定を Gemini に見せて、コメントをもらう（ヒント4）

import os
from google import genai
from google.genai import types
from schedule import get_today_events, events_to_text, CALENDAR_ID   # ヒント3の関数を借りる
from weather import get_today_weather


# Gemini の窓口（メモアプリの ai.py と同じ）
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"],
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(attempts=5),
    ),
)
MODEL = "gemini-3.8-flash"

# Gemini への「コメントのルール」（自分で考えて書く）
SYSTEM_PROMPT = """あなたは、私の予定を見て一言くれる秘書です。
次のルールを守ってコメントしてください。
1. 予定の詰まり具合、休憩をとれるか、を教えてほしい
2. 準備するもの、確認しておいた方が良い点を教えて欲しい
3. 秘書として振る舞ってほしい
4. 書いていない予定を勝手に想像しないように
5. 全体で5行くらい、箇条書きで
6. 天気について、準備しておくべきこと、気をつけることを教えて
"""


def comment_on_schedule(schedule_text, weather_text):
    """予定と天気を Gemini に送って、コメントの文章を返す"""
    prompt = f"次は今日の私の予定です。\n{schedule_text}\n{weather_text}"   # ← 空欄2
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,                                            # ← 空欄1
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),   # ← 空欄2
        )
    return response.text



if __name__ == "__main__":
    events = get_today_events(CALENDAR_ID)
    if not events:                          # 予定がないときは Gemini を呼ばない
        print("今日の予定はありません")
    else:
        schedule_text = events_to_text(events)
        print(schedule_text)
        print(comment_on_schedule(schedule_text,get_today_weather()))

