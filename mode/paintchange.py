import json,os
json_file_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'color.json')
json_file_path = os.path.abspath(json_file_path)
json_file_path1 = os.path.join(os.path.dirname(__file__), '..', 'data', 'use.json')
json_file_path1 = os.path.abspath(json_file_path1)
with open(json_file_path,"r") as f:
    data = json.load(f)
with open(json_file_path1,"r") as f:
    data1 = json.load(f)
userinput = int(input('1,2,3,4:'))
n = userinput-1
data1 = data["paint"][n]

with open(json_file_path1,"w") as s:
    json.dump(data1,s)