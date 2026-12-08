items = [{"id": i, "name": f"item-{i}"} for i in range(1, 6)]

api = FakeAPI(items, page_size=2, fail_first=2)
delays = []
client = Client(api, attempts=4, sleep=delays.append)

page1 = client.get("/items", {"page": 1})
print("page 1:", len(page1["items"]), "of", page1["total"])
print("delays:", delays)

collected = []
page = 1
while True:
    data = client.get("/items", {"page": page})
    collected.extend(data["items"])
    if len(collected) >= data["total"] or not data["items"]:
        break
    page += 1

print("collected:", len(collected))
print("names:", [x["name"] for x in collected])

try:
    client.get("/items/999")
except APIError as err:
    print("not found handled:", err)
