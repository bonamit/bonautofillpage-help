# Crops for a language's screenshots (shots_<lang>/), the same as the English ones: crop2.py's bar crops, plus the pop-up, ⚙ menu and New profile crops
import sys
from PIL import Image
L = sys.argv[1]; S = f'/home/claude/help/shots_{L}/'
def dark_box(f, y0):
  im = Image.open(S + f).convert('RGB'); W, H = im.size; px = im.load(); xs = []; ys = []
  for y in range(y0, H):
    for x in range(0, W, 2):
      r, g, b = px[x, y]
      if r < 50 and g < 50 and b < 50: xs.append(x); ys.append(y)
  return im, (max(min(xs) - 10, 0), max(min(ys) - 10, 0), min(max(xs) + 12, W), min(max(ys) + 10, H))
for src, dst, y0 in [('asks-submit.png', 'bar-asks-submit.png', 700), ('page-tried-to-send.png', 'bar-page-sent.png', 700), ('filled-and-sent.png', 'bar-filled-sent.png', 500)]:
  im, b = dark_box(src, y0); im.crop(b).save(S + dst)
im = Image.open(S + 'popup.png').convert('RGB'); W, H = im.size; bg = im.getpixel((W - 5, H - 5)); px = im.load()
last = max(y for y in range(H) if any(px[x, y] != bg for x in range(0, W, 3)))
im.crop((0, 0, 384, min(last + 12, H))).save(S + 'popup.png')
Image.open(S + 'settings-menu.png').crop((700, 0, 1280, 400)).save(S + 'settings-menu.png')
Image.open(S + 'new-profile.png').crop((380, 0, 900, 860)).save(S + 'new-profile.png')
print(L, 'cropped')
