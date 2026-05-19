import json
with open("data/color.json", 'r') as f:
    data = json.load(f)
colors = {  
    "black": (0, 0, 0),   
    "red": (0, 0, 255),   
    "green": (0, 255, 0), 
    "blue": (255, 0, 0),  
    "white": (255, 255, 255),
    "pink": (255, 0, 255),
    "sky": (255, 255, 0)
}
print("black\nred\ngreen\nblue\nwhite\npink\nsky")
userinput = input("")

if userinput in colors:
    selected_color = colors[userinput]
    data["color"] = selected_color
    print(f"Color updated to {selected_color}.")
with open("data/color.json", 'w') as f:
    json.dump(data, f, indent=4)
