import requests

BASE = "http://127.0.0.1:5000/"


response = requests.patch(BASE + "video/2", {"views": 250000, "likes": 2400})
print(response.json())