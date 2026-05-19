import json

with open("data/dat.json", "r") as f:
    dat = json.load(f)
try:
    dat["size"] = int(input("Enter the new size: "))
except:
    exit()
with open("data/dat.json", "w") as f:
    json.dump(dat, f, indent=4)
exit()