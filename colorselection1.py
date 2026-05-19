import os, cv2, shutil
import pyautogui
import json
import numpy as np
from pynput.mouse import Listener
with open("data/color.json") as f:
    deta = json.load(f)

width = 1920
height = 1080
windowname = "window"
clicked = False
def on_click(x, y, button, pressed):
    global click_detected, clicked_positionx, clicked_positiony
    if pressed:
        click_detected = True
        clicked_positionx = x
        clicked_positiony = y

def on_click1(x, y, button, pressed):
    global clicked
    clicked = pressed

listener1 = Listener(on_click=on_click1)
listener = Listener(on_click=on_click)
listener.start()
listener1.start()
img_array = np.ones((500, int(916.666666667), 3), dtype=np.uint8) * 255
import numpy as np
def calculate_y(x,constant1,constant2,constant3):
    px = 1+6*(x/1919)
    R = 1 - np.maximum(0, np.minimum(1, (-np.minimum(1, np.sin(np.pi * ((2 * px - 9) / 6 - constant1)) - 0.5))))
    G = 1 - np.maximum(0, np.minimum(1, (-np.minimum(1, np.sin(np.pi * ((2 * px - 9) / 6 - constant2)) - 0.5))))
    B = 1 - np.maximum(0, np.minimum(1, (-np.minimum(1, np.sin(np.pi * ((2 * px - 9) / 6 - constant3)) - 0.5))))
    return B*255, G*255, R*255

def selectcolor():
    while True:
        current_position = pyautogui.position()
        if clicked:
            i,j = current_position
            B,G,R = calculate_y(i,1/3,1,5/3)
            print(i,B,G,R)
            img_array[:, :] = [B,G,R]
            clicked_positionx, clicked_positiony = None, None
            cv2.putText(img_array, f"B,G,R: {int(B)}, {int(G)}, {int(R)}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imshow(windowname, img_array)
        if cv2.waitKey(1) & 0xFF == ord('e'):
            return B, G, R
B,G,R = selectcolor()
print(B,G,R)
with open("data/color.json", "r") as f:
    data = json.load(f)
data["color"] = [int(B),int(G),int(R)]
with open("data/color.json", "w") as f:
    json.dump(data,f,indent=4)
listener.stop()
listener1.stop()
cv2.destroyAllWindows()