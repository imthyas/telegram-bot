# =========================
# 1. IMPORTS (ALWAYS FIRST)
# =========================
import requests
from datetime import datetime
import time


# =========================
# 2. CONFIG (SETTINGS)
# =========================
TELEGRAM_TOKEN = "bot8537829741:AAEV5ofawBXGjF80U7FCUr_JPGSfg7Us-mE".strip()
CHAT_ID = "5413610789"

BASE_URL = "https://api.telegram.org/bot" + TELEGRAM_TOKEN


# =========================
# 3. TELEGRAM MODULE
# =========================
def send_telegram(message):
    try:
        url = BASE_URL + "/sendMessage"
        res = requests.post(
            url,
            data={"chat_id": CHAT_ID, "text": message},
            timeout=5
        )
        print("TG STATUS:", res.status_code)
        print("TG RESPONSE:", res.text)

    except Exception as e:
        print("TG ERROR:", e)


def test_telegram():
    send_telegram("🧪 BOT TEST: Telegram connection working")


# =========================
# 4. DATA ENGINE (PLACEHOLDER)
# =========================
def get_market_data():
    # Replace later with Yahoo / MT5 / API
    return {
        "price": 100,
        "trend": "BULL",
        "rsi": 55
    }


# =========================
# 5. STRATEGY ENGINE
# =========================
def analyze(data):
    price = data["price"]
    trend = data["trend"]
    rsi = data["rsi"]

    score = 50

    if trend == "BULL":
        score += 20
    else:
        score -= 20

    if rsi > 70:
        score -= 10
    elif rsi < 30:
        score += 10

    signal = "NO TRADE"
    if score >= 70:
        signal = "BUY"
    elif score <= 30:
        signal = "SELL"

    return score, signal


# =========================
# 6. EXECUTION ENGINE
# =========================
def run_bot():
    print("\n🔥 PRO BOT STARTED:", datetime.now())
    test_telegram()

    while True:
        data = get_market_data()
        score, signal = analyze(data)

        print("DATA:", data)
        print("SCORE:", score, "SIGNAL:", signal)

        if signal != "NO TRADE":
            msg = f"""
🚨 TRADE SIGNAL
Signal: {signal}
Price: {data['price']}
Trend: {data['trend']}
RSI: {data['rsi']}
Score: {score}
"""
            send_telegram(msg)

        time.sleep(10)  # loop delay


# =========================
# 7. START PROGRAM
# =========================
if __name__ == "__main__":
    run_bot()
