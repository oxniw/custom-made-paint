import json
with open("data/buttoncolor.json", "r") as f:
    data = json.load(f)
inputs = input("")
data[inputs] = []
for x in range(141):
    for y in range(141):
        data[inputs].append((x+141, y+141))
data.update(data)
with open("data/buttoncolor.json", "w") as f:
    json.dump(data, f, indent=4)