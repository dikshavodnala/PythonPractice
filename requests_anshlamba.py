import requests
import os

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print(response.status_code)

data = response.json()
print(data)

# os.makedirs("--path--")
# os.path.abspath(__file__)