import numpy as np

def calculate_y(width,x,constant1,constant2,constant3):
    px = 1+5*(x/width)
    R = np.maximum(0, np.minimum(1, (np.minimum(1, 0.9 * np.sin((px * np.pi) / 2.5 - constant1) - 0.27) * -1)))
    G = np.maximum(0, np.minimum(1, (np.minimum(1, 0.9 * np.sin((px * np.pi) / 2.5 - constant2) - 0.27) * -1)))
    B = np.maximum(0, np.minimum(1, (np.minimum(1, 0.9 * np.sin((px * np.pi) / 2.5 - constant3) - 0.27) * -1)))
    return B*255, G*255, R*255
def mycolor(height,my,B,G,R):
    G = G*(((my/height)*255)/255)
    R = R*(((my/height)*255)/255)
    B = B*(((my/height)*255)/255)
    return B,G,R
def mxcolor(width, mx,constant,haveR,haveG,haveB):
    R=(((mx/width)*255)*abs(constant-haveR))/255 +haveR
    G=(((mx/width)*255)*abs(constant-haveG))/255 +haveG
    B=(((mx/width)*255)*abs(constant-haveB))/255 +haveB
    R = max(0, min(255, R))
    G = max(0, min(255, G))
    B = max(0, min(255, B))
    return B,G,R
