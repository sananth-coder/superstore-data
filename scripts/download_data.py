import requests

url = "https://raw.githubusercontent.com/path/to/SampleSuperstore.csv"
response = requests.get(url)

with open("data/raw/SampleSuperstore.csv", "wb") as f:
    f.write(response.content)

print("✅ Data downloaded successfully!")
