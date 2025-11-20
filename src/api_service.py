#CALLS AN EXTERNAL API USING requests

import requests
from config import API_URL

# ------------------------------------------------
# 1. Call external API with the transformed payload
# ------------------------------------------------
def call_external_api(payload):
    try:
        print("🌐 Sending data to external API...")

        response = requests.post(API_URL, json=payload, timeout=5)

        if response.status_code in [200, 201]:
            print("✅ API call successful.")
            return True, response.json()

        else:
            print(f"❌ API returned error: {response.status_code}")
            return False, {"error": response.text}

    except requests.exceptions.Timeout:
        print("⏳ API Timeout! The server took too long to respond.")
        return False, {"error": "timeout"}

    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Cannot reach API.")
        return False, {"error": "connection_error"}

    except Exception as e:
        print("❌ Unknown error while calling API:", str(e))
        return False, {"error": str(e)}