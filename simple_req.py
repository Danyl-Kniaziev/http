import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1"
)

user = response.json()

print(f"ID: {user['id']}")
print(f"Ім'я: {user['name']}")
print(f"Логін: {user['username']}")
print(f"Email: {user['email']}")