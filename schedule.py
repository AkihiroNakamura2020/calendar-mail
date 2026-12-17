
# schedule.py：共有カレンダーから今日の予定を取る（ヒント3）

from datetime import datetime, timedelta, timezone
from googleapiclient.discovery import build
from auth import get_credentials          # ヒント2で作ったログインの関数を借りる

from settings import CALENDAR_ID      # 読むカレンダーの ID（settings.json から）
JST = timezone(timedelta(hours=9))         # 日本時間（世界標準時 +9時間）


def get_today_events(calendar_id):
    """今日（日本時間 0:00〜翌日 0:00）の予定をリストで返す"""
    now = datetime.now(JST)
    start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)   # 今日の 0:00
    end_of_day = start_of_day + timedelta(days=1)                         # ← 空欄1：明日の 0:00

    calendar = build("calendar", "v3", credentials=get_credentials())
    result = calendar.events().list(
        calendarId=calendar_id,
        timeMin=start_of_day.isoformat(),   # この時刻から
        timeMax=end_of_day.isoformat(),     # この時刻まで
        singleEvents=True,                  # 繰り返しの予定も1回ずつに分ける
        orderBy="startTime",                # 始まる時間の順に並べる
    ).execute()
    return result.get("items", [])


def events_to_text(events):
    """予定のリストを、1件1行の文章にする（memo_text と同じ考え方）"""
    text = ""
    for event in events:
        start = event["start"].get("dateTime", event["start"].get("date"))
        
        if len(start) > 10:
            # 時間指定がある予定（2026-12-16T15:30:00+09:00）
            formatted_start = f"{start[0:4]}年{start[5:7]}月{start[8:10]}日 {start[11:16]}"
        else:
            # 終日の予定（2026-12-16）
            formatted_start = f"{start[0:4]}年{start[5:7]}月{start[8:10]}日（終日）"
        title = event.get("summary", "（タイトルなし）")
        text += f"・{formatted_start} {title}\n"
    return text 


if __name__ == "__main__":
    events = get_today_events(CALENDAR_ID)
    print(events_to_text(events) or "今日の予定はありません")
