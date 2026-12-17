
# mail.py：今日の予定と Gemini のコメントを、メールで自分に送る（ヒント5）

import base64                              # メールを base64 の文字に直す道具箱
from datetime import datetime
from email.message import EmailMessage     # メールを作る道具箱
from googleapiclient.discovery import build
from schedule import get_today_events, events_to_text, CALENDAR_ID, JST
from comment import comment_on_schedule
from weather import get_today_weather
import subprocess
from auth import get_credentials, LoginRequired

from settings import MY_ADDRESS       # 送り先（自分）（settings.json から）


def notify(message):
    """Mac の画面の右上に通知を出す"""
    subprocess.run(["osascript", "-e", f'display notification "{message}" with title "calendar-mail"'])

def send_mail(to, subject, body):
    """to に、件名 subject・本文 body のメールを送る"""
    # ① メールを作る
    message = EmailMessage()
    message["To"] = to
    message["Subject"] = subject                  # ← 空欄1：件名を入れる欄の名前
    message.set_content(body)               # 本文を入れる

    # ② base64 の文字に直す
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

    # ③ Gmail の窓口を作って送る
    gmail = build("gmail", "v1", credentials=get_credentials())
    gmail.users().messages().send(userId="me", body={"raw": raw}).execute()   # ← 空欄2



def main():
    today = datetime.now(JST).strftime("%m月%d日")    # 例：12月16日
    events = get_today_events(CALENDAR_ID)
    weather=get_today_weather()

    if events:
        schedule_text = events_to_text(events)
        comment = comment_on_schedule(schedule_text,weather)
        body = f"【今日の予定】\n{schedule_text}\n【今日の天気】\n{weather}\n\n【秘書からのコメント】\n{comment}"
    else:
        body = f"今日の予定はありません。\n\n【今日の天気】\n{weather}"                                  # ← 空欄3：予定がない日の本文

    send_mail(MY_ADDRESS, f"今日の予定（{today}）", body)
    print("メールを送りました")


if __name__ == "__main__":
    try:
        main()
    except LoginRequired:                        # ← 空欄3：どの合図を受け取る？
        message = "ログインが切れました。python3.13 auth.py を実行してください"
        print(message)
        notify(message)