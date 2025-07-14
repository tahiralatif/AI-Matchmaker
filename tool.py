from agents import function_tool
import gspread
import requests
import os
from oauth2client.service_account import ServiceAccountCredentials
from dotenv import load_dotenv

load_dotenv()

@function_tool
def find_rishta(min_age: int) -> dict:
    """
    Retrieves user records from the 'RishtaData' Google Sheet and filters them based on a minimum age.

    Args:
        min_age (int): The minimum age to filter users. Only users with age greater than or equal to this value will be included.

    Returns:
        dict: A dictionary containing a list of filtered users under the key 'rishtay'.
    """

    # --- Step 1: Authorize Google Sheet access ---

    access =  [ 
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive",
     ]
    
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", access)
    client = gspread.authorize(creds)

    # _______________ Step 2: Open the sheet ____________
    sheet = client.open("RishtaData").sheet1
    print("access",sheet)


    # ______________ Step 3: Get all rows _____________

    data = sheet.get_all_records()

    filtered_data = [user for user in data if user["age"] >= min_age]
    return {"rishtay": filtered_data}


# ____________ websearch tool ___________

@function_tool
def google_search(query: str)-> dict:
    """
    Google pe search karta hai kisi bhi query ko, SerpAPI use karke.
    """
    api_key = os.getenv("SERPAPI_API_KEY")
    url = "https://serpapi.com/search.json"

    params = {
        "q": query,
        "api_key": api_key,
        "engine": "google"
    }

    response = requests.get(url= url, params= params)
    data = response.json()

    
    results = []
    for result in data.get("organic_results", [])[:3]:
        results.append({
            "title": result.get("title"),
            "link": result.get("link"),
            "snippet": result.get("snippet")
        })

    return {"results": results}






