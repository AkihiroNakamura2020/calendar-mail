
# auth.py：Google にログインして、通行証（token.json）を用意する（ヒント2）

import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.exceptions import RefreshError   # 通行証の更新に失敗したときのエラー



class LoginRequired(Exception):
    """ブラウザでのログインが必要なことを知らせる合図"""


# 何を許可してもらうか（カレンダーを読む・メールを送る）
SCOPES = [
    "https://www.googleapis.com/auth/calendar.readonly",
    "https://www.googleapis.com/auth/gmail.send",
]

HERE = os.path.dirname(__file__)
CREDENTIALS_PATH = os.path.join(HERE, "credentials.json")   # 鍵
TOKEN_PATH = os.path.join(HERE, "token.json")               # 通行証


def get_credentials():
    """通行証を用意して返す（なければブラウザでログインする）"""
    creds = None

    # ① 前にもらった通行証があれば読み込む
    if os.path.exists(TOKEN_PATH):                    # ← 空欄1：ファイルがあるか
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

    # ② 通行証が使えるなら、そのまま返す
    if creds and creds.valid:
        return creds

    # ③ 期限切れなら更新する。なければブラウザでログインする
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
        except RefreshError:
            creds = None                # この通行証はもう使えない

    # ④ それでも使えなければ、ログインが必要
    if not creds or not creds.valid:
        if os.environ.get("AUTO_RUN"):  # 毎朝の自動実行のときは
            raise  LoginRequired("ログインが切れました")   # ← 空欄2：合図を出して止まる
        flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
        creds = flow.run_local_server(port=0)

    # ⑤ 新しい通行証を保存する
    with open(TOKEN_PATH, "w", encoding="utf-8") as f:   # ← 空欄2：上書きで書くモード
        f.write(creds.to_json())
    return creds


if __name__ == "__main__":
    # 試し：見えているカレンダーの名前と ID を全部出す
    creds = get_credentials()
    calendar = build("calendar", "v3", credentials=creds)   # カレンダーの窓口を作る
    result = calendar.calendarList().list().execute()
    for cal in result.get("items", []):
        print(cal["summary"], "→", cal["id"])                       # ← 空欄3：名前（summary）と ID（id）
