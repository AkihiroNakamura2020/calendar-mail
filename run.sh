#!/bin/zsh
# run.sh：毎朝の予約（launchd）から呼ばれて mail.py を動かす

# launchd は ~/.zshrc を読まないので、ここで読んで GEMINI_API_KEY を用意する
source ~/.zshrc >/dev/null 2>&1

# 自動実行の印（auth.py はこれを見て、ブラウザを開かずに通知する）
export AUTO_RUN=1

cd "$(dirname "$0")"
echo "=== $(date '+%Y-%m-%d %H:%M:%S') 開始 ==="
/Library/Frameworks/Python.framework/Versions/3.13/bin/python3.13 mail.py
