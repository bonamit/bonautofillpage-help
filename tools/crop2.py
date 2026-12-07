# Crops from the new full shots: the fill bar alone (dark pill) and the pop-up to its content
from PIL import Image
S='/home/claude/help/shots2/'
def dark_box(f, y0):
  im=Image.open(S+f).convert('RGB'); W,H=im.size; px=im.load(); xs=[];ys=[]
  for y in range(y0,H):
    for x in range(0,W,2):
      r,g,b=px[x,y]
      if r<50 and g<50 and b<50: xs.append(x); ys.append(y)
  return im,(max(min(xs)-10,0),max(min(ys)-10,0),min(max(xs)+12,W),min(max(ys)+10,H))
for src,dst,y0 in [('asks-submit.png','bar-asks-submit.png',700),('page-tried-to-send.png','bar-page-sent.png',700),('filled-and-sent.png','bar-filled-sent.png',500)]:
  im,b=dark_box(src,y0); c=im.crop(b); c.save(S+dst); print(dst,c.size)
im=Image.open(S+'popup.png').convert('RGB'); W,H=im.size; bg=im.getpixel((W-5,H-5)); px=im.load()
last=max(y for y in range(H) if any(px[x,y]!=bg for x in range(0,W,3)))
im.crop((0,0,W,min(last+12,H))).save(S+'popup.png'); print('popup',W,last+12)
