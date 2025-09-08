import requests
import pandas as pd 
import os


folder = "mydata"
os.makedirs(folder, exist_ok=True)

# API
url = ""
response = requests.get(url)

if response.status_code != 200:
    print("error! This request was unsucceseful", response.status_code)
    exit()

users = response.json()
df = pd.DataFrame(users)

df.to_csv(os.path.join(folder, "users.csv"), index=False)
df.to_excel(os.path.join(folder, "users.xlsx"), index=False)
df.to_json(os.path.join(folder, "users.json"), orient="records", indent=2)
df.to_html(os.path.join(folder, "users.html"), index=False)

# خلاصه
print("تعداد کاربران:", len(df))
print("چند ردیف اول داده‌ها:")
print(df[["id", "name", "email"]].head())