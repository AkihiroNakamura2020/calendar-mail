
# weather.py：今日1日の天気予報を取る（ヒント6）

import requests

URL = "https://api.open-meteo.com/v1/forecast"
CITY = "東京"                  # 自分の住んでいる都市に変える
LAT, LON = 35.68, 139.76       # その都市の緯度・経度（agent.py の CITIES にもある）


def weather_name(code):
    """天気コードを「晴れ」「雨」などの言葉にする"""
    # ここに agent.py の if / elif を持ってくる
    # 最後は weather ではなく、言葉を return する
    # 例：APIから天気コードを取り出す（変数名は自分のコードに合わせてください）
    
    if code in (0, 1):
        weather = "晴れ"
    elif code in (2, 3, 45, 48):
        weather = "曇り"
    elif 51 <= code <= 67 or code in (80, 81, 82):
        weather = "雨"
    elif 71 <= code <= 77 or code in (85, 86):
        weather = "雪"
    elif code == 95:
        weather = "雷雨"
    else:
        weather = "その他"

    return weather


def get_today_weather():
    """今日の天気・最高気温・最低気温・降水確率を、1行の文章で返す"""
    params = {
        "latitude": LAT,
        "longitude": LON,
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "timezone": "Asia/Tokyo",
        "forecast_days": 1,         # 今日の1日分だけ
    }
    res = requests.get(URL, params=params, timeout=10)
    daily = res.json()["daily"]

    code = daily["weather_code"][0]                  # ← 空欄1
    t_max = daily["temperature_2m_max"][0]
    t_min = daily["temperature_2m_min"][0]
    rain = daily["precipitation_probability_max"][0]
    return f"{CITY}の今日の天気：{weather_name(code)}、最高{t_max}℃・最低{t_min}℃、降水確率{rain}%"


if __name__ == "__main__":
    print(get_today_weather())
