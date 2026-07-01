import requests

base_url = "http://127.0.0.1:5000/api/users"

response1 = requests.get(f"{base_url}")
print(response1.json())
new_user = {"name": "赵六", "email": "zhaoliu@qq.com"}
response2 = requests.post(base_url, json=new_user)
print(response2.json())
response3 = requests.get(f"{base_url}/1")
print(response2.json())
response4 = requests.get(f"{base_url}")
print(response4.json())
