import requests
from requests.auth import HTTPDigestAuth

username = "admin"
password = "123456"

url = "http://IP/ISAPI/System/deviceInfo"

auth = HTTPDigestAuth(username, password)

response = requests.get(url, auth=auth, verify=False)
print(response.status_code)
print(response.text)