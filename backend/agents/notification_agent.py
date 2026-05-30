import requests
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_telegram(message: str):
    if not BOT_TOKEN or not CHAT_ID:
        print("[NOTIFY] Telegram not configured — skipping")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        response = requests.post(url, json={
            "chat_id": CHAT_ID,
            "text": message,
            "parse_mode": "HTML"
        })
        if response.status_code == 200:
            print("[NOTIFY] Telegram alert sent successfully")
        else:
            print(f"[NOTIFY] Telegram failed: {response.text}")
    except Exception as e:
        print(f"[NOTIFY] Error sending Telegram: {e}")


def format_alert(incident_data: dict, root_cause: str, solutions: list) -> str:
    now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    top_fix = solutions[0]["action"] if solutions else "Manual investigation needed"

    return f"""
⚡ <b>SENTINELAI ALERT</b>

🕐 <b>Time:</b> {now}
🔴 <b>Severity:</b> CRITICAL

📊 <b>Metrics:</b>
  CPU: {incident_data['cpu']}%
  RAM: {incident_data['ram']}%
  Disk: {incident_data['disk']}%

🤖 <b>AI Analysis:</b>
{root_cause[:300]}

💡 <b>Top Fix:</b>
{top_fix}

<i>Check your SentinelAI dashboard for full details</i>
"""


def notify(incident_data: dict, root_cause: str, solutions: list):
    message = format_alert(incident_data, root_cause, solutions)
    send_telegram(message)