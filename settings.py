# settings.py：人に見せたくない設定を settings.json から読む
# settings.json は .gitignore で GitHub に上げないようにしてある。
# 初めて使うときは settings_sample.json をコピーして settings.json を作る。

import json
import os

HERE = os.path.dirname(__file__)

with open(os.path.join(HERE, "settings.json"), encoding="utf-8") as f:
    _settings = json.load(f)

CALENDAR_ID = _settings["calendar_id"]   # 読むカレンダーの ID（共有元のメールアドレスなど）
MY_ADDRESS = _settings["my_address"]     # メールの送り先（自分）
