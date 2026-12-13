import numpy as np,struct,glob
from PIL import Image
files=sorted(glob.glob('at/*13'))
sheet=Image.new('RGB',(4*295,5*176),'#634d8b')
for n,f in enumerate(files):
 fp=open(f,'rb');x,y=struct.unpack('ii',fp.read(8));pa=np.fromfile(fp,'uint8',5*44*66*4).reshape(5,44,66,4)
 try:im=Image.frombytes('RGBA',(896,540),fp.read())
 except:continue
 im.paste(Image.fromarray(pa[n%5]),(x,y))
 im.thumbnail((295,176));sheet.paste(im,((n%4)*295,n//4*176),im)
sheet.save('grid.png')
