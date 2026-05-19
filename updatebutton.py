import json
with open("data/buttoncolor.json", "w") as f:
    data = json.load(f)
inputs = input("")
data[inputs].clear()
for x in range(141):
    for y in range(141):
        data[inputs].append((x+11, y+14))
with open("data/buttoncolor.json", "w") as f:
    json.dump(data, f, indent=4)