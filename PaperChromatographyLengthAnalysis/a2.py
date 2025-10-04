from PIL import Image, ImageOps
filepath = input("Enter your filepath:( without Quotation marks ) : ")
WidthT = input("Enter Width of the strip in mm : ")
p = input("Enter Threshold value : ")
p = int(p)
WidthT = float(WidthT)
img = Image.open(filepath)
imgi = ImageOps.grayscale(img)
imgt = imgi.point(lambda x: 255 if x > p else 0)# p = 118

Width = img.width
Height = img.height
Size = img.size
HeightT = Height*WidthT/Width
print("Width = "+str(WidthT)+" mm")
print("Height = "+str(HeightT)+" mm")
px = [[0] * Height for _ in range(Width)]
i = 0
j=0
for x in range(0,Width):
    for y in range(0,Height):
        coordinate = x, y = x, y
        px[x][y] = imgt.getpixel(coordinate)
        if px[x][y] == 0 :
            i+=1
        else :
            j+=1
            
i = i/Width
j = j/Width
#print(px)
print("Black = " + str(i))
print("White = "+str(j))
pq = i*WidthT/Width
print("Length = "+str(pq)+ " mm")
x = input("Plese press Enter to exit...")