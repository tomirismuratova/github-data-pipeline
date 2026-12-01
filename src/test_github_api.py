import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")

if not TOKEN:
    raise ValueError("GitHub token was not found in .env")

url = "https://api.github.com/user"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28"
}

response = requests.get(url, headers=headers, timeout=30)

print("Status code:", response.status_code)

if response.status_code == 200:
    print("GitHub API connection successful!")
    print("Authenticated user:", response.json()["login"])
else:
    print("API error:", response.text)
