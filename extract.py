import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

users = response.json()

df = pd.DataFrame(users)

df = df[["id", "name", "username", "email"]]

df.to_csv("data/users.csv", index=False)

print("CSV created successfully")