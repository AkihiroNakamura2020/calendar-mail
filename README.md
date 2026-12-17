# 今日の予定に秘書がコメントするメール

Google カレンダーから今日の予定を取り、今日の天気と一緒に Gemini に見せて、秘書のようなコメントを付けて Gmail で自分に送るプログラムです。Python の勉強のために作りました。

## 届くメールの例
```
【今日の予定】
・2026年12月17日（終日） AIアプリ作成

【今日の天気】
東京の今日の天気：雨、最高6.9℃・最低5.2℃、降水確率100%

【秘書からのコメント】
・本日は終日「AIアプリ作成」ですので、ご自身のペースで適宜休憩を取っていただけます。
・本日は雨で最高気温6.9℃と冷え込みますので、傘と寒さ対策をお忘れなく。
```

## ファイル
| ファイル | 役割 |
|---|---|
| `auth.py` | Google にログインして、通行証（`token.json`）を用意する |
| `schedule.py` | カレンダーから今日の予定を取り、1件1行の文章にする |
| `weather.py` | Open-Meteo から今日の天気予報を取る |
| `comment.py` | 予定と天気を Gemini に見せて、コメントをもらう |
| `mail.py` | 予定・天気・コメントをメールで送る |
| `settings.py` | 人に見せたくない設定を `settings.json` から読む |
| `run.sh` | 毎朝の自動実行（macOS の launchd）から呼ぶためのスクリプト |

## 動かし方
1. **Google Cloud の準備**：プロジェクトを作り、Google Calendar API と Gmail API を有効にする。OAuth 同意画面（外部・テスト中）で自分をテストユーザーに入れ、「デスクトップ アプリ」の OAuth クライアントを作って、JSON を `credentials.json` という名前でこのフォルダに置く。
2. **部品を入れる**
   ```
   python3 -m pip install -r requirements.txt
   ```
3. **設定ファイルを作る**：`settings_sample.json` をコピーして `settings.json` を作り、読むカレンダーの ID と、送り先のメールアドレスを入れる。
   ```
   cp settings_sample.json settings.json
   ```
4. **Gemini の APIキーを環境変数に入れる**（キーはコードに書かない）
   ```
   export GEMINI_API_KEY="（Google AI Studio で作ったキー）"
   ```
5. **ログインする**（初回だけブラウザが開く）
   ```
   python3 auth.py
   ```
6. **送る**
   ```
   python3 mail.py
   ```

天気の都市は `weather.py` の `CITY` と `LAT, LON` で変えられます。

## 注意
- `credentials.json`・`token.json`・`settings.json` は人に見せないでください（`.gitignore` で GitHub に上がらないようにしてあります）。
- OAuth 同意画面が「テスト中」のままだと、ログインは7日で切れます。自動実行中に切れたときは、ブラウザを開かずに Mac に通知を出します（環境変数 `AUTO_RUN` があるとき）。
- 予定と天気は Gemini に送られます。
