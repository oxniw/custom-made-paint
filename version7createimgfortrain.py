import os, cv2, shutil,base64
import pyautogui
import json
import string, random
import numpy as np
from PIL import Image
from pynput.mouse import Listener
import asyncio
import subprocess
from collections import deque
click_detected = False
clicked_positionx, clicked_positiony = None, None
clicked = False
windowname = "window"
color = [255,255,255]

def randomname(length=8):
    name = ''.join(random.choices(string.ascii_lowercase, k=length))
    return name
def on_click(x, y, button, pressed):
    global click_detected, clicked_positionx, clicked_positiony
    if pressed:
        click_detected = True
        clicked_positionx = x
        clicked_positiony = y

def on_click1(x, y, button, pressed):
    global clicked
    clicked = pressed
def flood_fill_rgb(img_array, pixel_x, pixel_y, new_color):
    target_color = img_array[pixel_x, pixel_y, :].copy()
    if np.array_equal(target_color, new_color):
        return
    height, width = img_array.shape[:2]
    queue = deque([(pixel_x, pixel_y)])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        x, y = queue.popleft()
        if x < 0 or x >= width or y < 0 or y >= height:
            continue
        if not np.array_equal(img_array[x, y, :], target_color):
            continue
        img_array[x, y, :] = new_color
        for dx, dy in directions:
            queue.append((x + dx, y + dy))


listener1 = Listener(on_click=on_click1)
listener = Listener(on_click=on_click)
listener.start()
listener1.start()


with open("data/data.json", "r") as f:
    data = json.load(f)
with open("data/buttoncolor.json", "r") as f:
    lisd = json.load(f)

width = data["width"]
height = data["height"]
img_array = np.zeros((28, int(28), 3), dtype=np.uint8) * 255
print(img_array.shape)
mode = "square"
lisss = []
async def paint():
    global clicked_positionx, clicked_positiony, color, clicked, mode,img_array,pic
    while True:
        img_array1 = img_array
        try:
            with open("data/dat.json", "r") as f:
                dat = json.load(f)
                size = dat["size"]
        except:
            size = 0
        current_position = pyautogui.position()
        if clicked_positionx is not None and clicked_positiony is not None:
            if [clicked_positionx, clicked_positiony] in lisd["black"]:
                subprocess.Popen(["start", "cmd", "/c", "python", "colorselection.py"], shell=True)
                asd = True
                while asd:
                    key2 = cv2.waitKey(0)
                    if key2 == ord('x'):
                        asd = False
                with open("data/color.json", "r") as f:
                    detacolor1 = json.load(f)
                try:
                    color = detacolor1["color"]
                except:
                    pass
            elif [clicked_positionx, clicked_positiony] in lisd["red"]:
                subprocess.Popen(["start", "cmd", "/c", "python", "nextgen.py"], shell=True)
                asd = True
                while asd:
                    key2 = cv2.waitKey(0)
                    if key2 == ord('x'):
                        asd = False
                with open("data/color.json", "r") as f:
                    colorss = json.load(f)
                color = colorss["color"]
            elif [clicked_positionx, clicked_positiony] in lisd["white"]:
                subprocess.Popen(["start", "cmd", "/c", "python", "resize.py"], shell=True)
            elif [clicked_positionx, clicked_positiony] in lisd["green"]:
                subprocess.Popen(["start", "cmd", "/c", "python", "colorselection1.py"], shell=True)
                asd = True
                while asd:
                    key2 = cv2.waitKey(0)
                    if key2 == ord('x'):
                        asd = False
                with open("data/color.json", "r") as f:
                    detacolor1 = json.load(f)
                try:
                    color = detacolor1["color"]
                except:
                    pass
            elif [clicked_positionx, clicked_positiony] in lisd["blue"]:
                subprocess.Popen(["start", "cmd", "/c", "python", "mode.py"], shell=True)
                asd = True
                while asd:
                    key2 = cv2.waitKey(0)
                    if key2 == ord('x'):
                        asd = False
                with open("data/use.json", "r") as f:
                    mode1 = json.load(f)
                with open("data/file.json","r") as f:
                    pic = json.load(f)
                    try:
                        img_base64 = pic["file"]
                        img_data = base64.b64decode(img_base64)
                        img_array = np.frombuffer(img_data, dtype=np.uint8)
                        img_array = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
                        img_array = cv2.resize(img_array,((int(28)), 28),interpolation=cv2.INTER_AREA)
                    except :
                        img_array = img_array1
                        mode = mode1
                        continue
                mode = mode1
            elif [clicked_positionx, clicked_positiony] in lisd["pink"]:
                pass
            elif [clicked_positionx, clicked_positiony] in lisd["size"]:
                pass
            elif [clicked_positionx, clicked_positiony] in lisd["color"]:
                pass
            print(color)
            clicked_positionx, clicked_positiony = None, None
        if clicked:
            i, j = current_position
            if mode == "square":
                for x in range(-size//2, size//2 + 1):
                    for y in range(-size//2, size//2 + 1):
                        pixel_x = int(j * (28 / 1080)) + x
                        pixel_y = int(i * (28 / 1920)) + y
                        if 0 <= pixel_x < img_array.shape[0] and 0 <= pixel_y < img_array.shape[1]:
                            img_array[pixel_x, pixel_y, :] = color
            elif mode == "circle":
                for x in range(-size, size + 1):
                    for y in range(-size, size + 1):
                        if x**2 + y**2 <= size**2:
                            pixel_x = int(j * (28 / 1080)) + x
                            pixel_y = int(i * (28 / 1920)) + y
                            if 0 <= pixel_x < img_array.shape[0] and 0 <= pixel_y < img_array.shape[1]:
                                img_array[pixel_x, pixel_y, :] = color
            elif mode == "copycolor":
                if clicked:
                    pixel_x = int(j * (28 / 1080))
                    pixel_y = int(i * (28 / 1920))
                    getcolor = img_array[pixel_x, pixel_y, :]
                    color = getcolor
                    mode = "square"
            elif mode == "fill":
                if clicked:
                    pixel_x = int(j * (28 / 1080))
                    pixel_y = int(i * (28 / 1920))
                    x,y= 28,int(28)
                    try:
                        flood_fill_rgb(img_array, pixel_x, pixel_y, color)
                    except:
                        mode = "square"
        resized = cv2.resize(img_array,(int(width / 5)*3,int(height / 5)*3))
        cv2.imshow(windowname, resized)
        
        if cv2.waitKey(1) & 0xFF == ord('e'):
            break
        await asyncio.sleep(0.01)
    return resized, img_array
async def main():
    resized, img_array = await paint()
    return resized, img_array
for i in range(30):
    img_array = np.zeros((28, int(28), 3), dtype=np.uint8) * 255
    resized, img_array = asyncio.run(main())
    reset = {"file":""}
    modes = "square"
    with open("data/file.json", "w") as f:
        json.dump(reset,f)
    with open("data/use.json", "w") as f:
        json.dump(modes,f)
    img_array = cv2.cvtColor(img_array, cv2.COLOR_BGR2RGB)
    tosave = Image.fromarray(img_array)
    name = randomname(random.randint(1, 6))
    tosave.save(f"empty]{name}.png")
    shutil.move(f"empty]{name}.png", os.path.join("imghaddone", f'empty]{name}.png'))
listener.stop()
listener1.stop()
cv2.destroyAllWindows()