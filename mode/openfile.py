import json,os,PIL,cv2
import numpy as np
import base64
try:
    json_file_path1 = os.path.join(os.path.dirname(__file__), '..', 'data', 'file.json')
    json_file_path1 = os.path.abspath(json_file_path1)
    with open(json_file_path1,"r") as f:
        data2 = json.load(f)
    data1 = (input("filepath string:"))
    data1 = data1.strip('"')
    file_extension = os.path.splitext(data1)[1]
    img_array = cv2.imread(data1)
    _, buffer = cv2.imencode(f'{file_extension}', img_array)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    with open(json_file_path1, "r") as f:
        data2 = json.load(f)
    data2["file"] = img_base64
    with open(json_file_path1, "w") as f:
        json.dump(data2, f)
except:
    exit()