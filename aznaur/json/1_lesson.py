import requests

# response = requests.get('https://jsonplaceholder.typicode.com/users')

# if response.status_code == 200:
#     users = response.json()
#     for user in users:
#         # a = user['username']
#         # if a[0].lower() == "s":
#         d = user['address']
#         if "7" in d['zipcode']:
#                 print(f"Name: {user['name']}, username: {user['username']}, zipcode: {d['zipcode']}")


# responce = requests.get("https://jsonplaceholder.typicode.com/comments")
# arr = []
# if responce.status_code == 200:
#     users = responce.json()
#     for user in users:
#         a = user["name"].split()
#         if len(a) >= 6:
#             arr.append(user)

# def s(d):
#     return d["email"]

# sorted_arr = sorted(arr, key=s)
# print(sorted_arr)   
ss = []
responce = requests.get('https://jsonplaceholder.typicode.com/users')
if responce.status_code == 200:
    users = responce.json()
    for user in users:
        use = user['address']
        geo = use['geo']
        if float(geo['lat']) > 0:
            if float(geo['lng']) < 0:
                ss.append(user)

def s(d):
    return d["name"]
sort = sorted(ss, key=s)
print(ss)