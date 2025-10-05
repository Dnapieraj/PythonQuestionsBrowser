import requests
import json
import webbrowser
from datetime import datetime, timedelta

timeBefore = timedelta(weeks=1)
searchDate = datetime.today() - timeBefore

params = {
    "site": "stackoverflow",
    "tagged": "python",
    "sort": "votes",
    "order": "desc",
    "fromdate": int(searchDate.timestamp()),
    "min": 15,
}


r = requests.get("https://api.stackexchange.com/2.3/questions", params)

try:
    questions = r.json()
except json.decoder.JSONDecodeError:
    print('Niepoprawny format')
else:
    for question in questions['items']:
        webbrowser.open_new_tab(question['link'])