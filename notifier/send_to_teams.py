import requests
import json
import os

FLOW_URL = os.getenv("FLOW_URL") or https://teams.microsoft.com/l/channel/19%3A8fc2e80b859b4f9e8c3be362dd0beec2%40thread.tacv2/Order%20alerts?groupId=f9ec22ba-7fa4-4091-ab2c-91ebb18e56d6&tenantId=5db95e4a-0940-4620-b513-5e26316ae068

def send_message(event_type, message):
    payload = {
        "event_type": event_type,
        "message": message
    }

    response = requests.post(
        FLOW_URL,
        json=payload,
        timeout=10
    )

    response.raise_for_status()
    print("Message sent to Teams via Flow")

if __name__ == "__main__":
    send_message(
        event_type="test_event",
        message="Hello from Python 👋 This is a test message."
    )
