from agents import function_tool
import os
import requests
import gspread
from oauth2client.service_account import ServiceAccountCredentials



# ✅ TOOL 1: Fetch Rishta Data from Google Sheet
@function_tool
def find_rishta(gender: str, city: str, min_age: int) -> dict:
    """
    Retrieves potential matches from Google Sheet where:
    - gender matches
    - city matches
    - age is >= min_age

    Returns a list of matches under key 'matches'
    """
    scopes = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive",
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scopes)
    client = gspread.authorize(creds)
    sheet = client.open("RishtaData").sheet1
    all_data = sheet.get_all_records()

    filtered = [
        user for user in all_data
        if user.get("age", 0) >= min_age
        and user.get("gender", "").lower() == gender.lower()
        and user.get("city", "").lower() == city.lower()
    ]

    return {"matches": filtered}



# ✅ TOOL 2: Google Search via Custom Search API
@function_tool
def google_custom_search(query: str) -> dict:
    """
    Performs a Google search using the Custom Search JSON API.
    Returns top 3 results.
    """
    key = os.getenv("GOOGLE_CSE_KEY")
    cx = os.getenv("GOOGLE_CSE_CX")

    if not key or not cx:
        return {"error": "❌ Missing API key or CX ID in environment variables."}

    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": key,
        "cx": cx,
        "q": query,
        "num": 3
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return {"error": f"❌ Google API Error {response.status_code}: {response.text}"}

    data = response.json()
    items = data.get("items", [])

    if not items:
        return {"results": [{"title": "No result found", "link": "N/A", "snippet": "No data available"}]}

    results = []
    for item in items:
        results.append({
            "title": item.get("title"),
            "link": item.get("link"),
            "snippet": item.get("snippet")
        })

    return {"results": results}



# ✅ TOOL 3: WhatsApp Sender (via UltraMsg)
@function_tool
def send_whatsapp_ultramsg(to_number: str, message: str) -> dict:
    """
    Sends a WhatsApp message using UltraMsg API.
    Args:
        to_number (str): Recipient’s WhatsApp number (e.g., "+923151082542").
        message (str): Content of the message.
    Returns:
        dict: Status and response or error message.
    """
    instance_id = os.getenv("ULTRAMSG_INSTANCE_ID")
    token = os.getenv("ULTRAMSG_TOKEN")
    url = f"https://api.ultramsg.com/{instance_id}/messages/chat"

    payload = {
        "token": token,
        "to": to_number,
        "body": message
    }

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        return {"status": "sent", "response": response.json()}
    else:
        return {"status": "failed", "error": response.text}
