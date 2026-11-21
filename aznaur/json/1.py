import requests 

responce = requests.get('https://jsonplaceholder.typicode.com/posts')

if responce.status_code == 200:
    user = responce.json()
    print(user)