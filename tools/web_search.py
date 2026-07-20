import os
import requests
from dotenv import load_dotenv
from config import WEB_SEARCH_RESULTS

load_dotenv()

class WebSearch:

    def __init__(self):
        self.api_key = os.getenv("TAVILY_API_KEY")

        if not self.api_key:
            raise ValueError("TAVILY_API_KEY is not set.")

    def search(self, query):

        url = "https://api.tavily.com/search"

        payload = {
            "api_key": self.api_key,
            "query": query,
            "search_depth": "basic",
            "max_results": WEB_SEARCH_RESULTS
        }

        response = requests.post(url, json=payload)

        response.raise_for_status()

        data = response.json()

        return data.get("results", [])