import requests
from requests.auth import HTTPDigestAuth
import json

username = "admin"
password = "123456"

auth = HTTPDigestAuth(username, password)

url = "http://IP/ISAPI/AccessControl/UserInfo/search?format=json"

data = {
    "UserInfoSearchCond": {
        "searchID": "1",
        "searchResultPosition": 1,
        "maxResults": 1, # только 30 ответов
        "userType": "normal" # выводит всёх нормальных пользователь
    }
}
response = requests.post(url=url, auth=auth, data=json.dumps(data))
print(response.status_code)
print(response.text)