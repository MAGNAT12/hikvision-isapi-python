import requests
from requests.auth import HTTPDigestAuth

username = "admin"
password = "123456"

auth = HTTPDigestAuth(username, password)

url = "http://IP/ISAPI/AccessControl/AcsEvent?format=json"

# Укижите время за периуд который вам нужен
start_time_str = "2025-11-16T00:00:00" 
end_time_str = "2025-11-16T23:59:59"

data = {
    "AcsEventCond": {
        "searchID": "1",
        "searchResultPosition": 0, 
        "maxResults": 1, # Максимум событий за один запрос
        "major": 5, # Только взоды
        "minor": 75, # Вход по лицу
        "startTime": start_time_str,
        "endTime": end_time_str
    }
}

response = requests.post(url, auth=auth, json=data, timeout=30)
print(response.status_code)
print(response.text)

'''
Есть проблема с которой я толкнулся,
она заключаеться в том что при запросе
можно получить только 30 ивентов за время 
которые вы указали. То есть если вы указали
время с 2025-01-01T00:00:00Z до 025-01-1T23:59:59Z,
вернёт только 30 самых первых результатов.
''' 
