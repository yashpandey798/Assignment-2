import requests

API_URL = "https://anapioficeandfire.com/api/houses"

def fetch_all_houses():
    houses = []
    page = 1
    while True:
        response = requests.get(API_URL, params={"page": page, "pageSize": 50})
        response.raise_for_status()
        data = response.json()
        if not data:
            break
        houses.extend(data)
        page += 1
    return houses

def get_sorted_houses():
    raw = fetch_all_houses()
    result = [
        {"name": h.get("name", "Unknown"), "region": h.get("region", "Unknown")}
        for h in raw
    ]
    return sorted(result, key=lambda x: x["name"])

def write_to_file(houses, filename="houses_output.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Houses of Ice and Fire\n")
        f.write("=" * 60 + "\n\n")
        for h in houses:
            f.write(f"{h['name']:<50} {h['region']}\n")
    return filename