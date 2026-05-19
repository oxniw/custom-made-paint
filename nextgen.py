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

def mycolor(my,B,G,R):
    G = G*(((my/height)*255)/255)
    R = R*(((my/height)*255)/255)
    B = B*(((my/height)*255)/255)
    return B,G,R
def mxcolor(mx,constant,haveR,haveG,haveB):
    R=(((mx/width)*255)*abs(constant-haveR))/255 +haveR
    G=(((mx/width)*255)*abs(constant-haveG))/255 +haveG
    B=(((mx/width)*255)*abs(constant-haveB))/255 +haveB
    R = max(0, min(255, R))
    G = max(0, min(255, G))
    B = max(0, min(255, B))
    return B,G,R

def selectcolor():
    while True:
        current_position = pyautogui.position()
        if clicked:
            i,j = current_position
            B,G,R = mycolor(j,deta["color"][0],deta["color"][1],deta["color"][2])
            check = np.array([B,G,R])
            constant = np.max(check)
            B,G,R  = mxcolor(i,constant,R,G,B)
            #print(mycolor(j))
            img_array[:, :] = [B, G, R]
            clicked_positionx, clicked_positiony = None, None
            cv2.putText(img_array, f"B,G,R: {int(B)}, {int(G)}, {int(R)}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            print(B,G,R)
        cv2.imshow(windowname, img_array)
        if cv2.waitKey(1) & 0xFF == ord('e'):
            return B,G,R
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