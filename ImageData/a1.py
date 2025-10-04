from PIL import Image,ImageOps
import colorsys
filepath = input("Enter your filepath:( without Quotation marks ) : ")
img = Image.open(filepath)
imgi = ImageOps.grayscale(img)
imgt = imgi.point(lambda x: 255 if x > 118 else 0)
#imgt.save("Threshold.png")
i = 0
red = 0
green = 0
blue = 0
intenti=0
Width = img.width
Height = img.height
Size = img.size
#print ( str(Width) + " " + str(Height) + "  " + str(Size))
for x in range(0,Width):
    for y in range(0,Height):
        coordinate = x, y = x, y
        px = img.getpixel(coordinate)
        pxi = imgi.getpixel(coordinate)
        #print (px)
        #print(pxi)
        i+=1
        red+=px[0]
        green+=px[1]
        blue+=px[2]
        intenti+=pxi

red = red/i
green = green/i
blue = blue/i
intenti = intenti*100/(i*255)
r = red/255
g = green/255
b = blue/255
(h, s, v)= colorsys.rgb_to_hsv(r,g,b)
h = h*359
s = s*100
v = v*100
#print(i)
print("red = "+str(red)+"\ngreen = "+str(green)+"\nblue = "+str(blue))
print("hue = "+str(h)+" degree"+"\nsaturation = "+str(s)+"%"+"\nvalue = "+str(v)+"%")
print("Intensity Or Brightness = "+str(intenti)+"%")
print("Colour Density :")
print("red density = "+str(r)+"\ngreen density = "+str(g)+"\nblue density = "+str(b))
img.show()
imgi.show()
imgt.show()
x = input("Plese press Enter to exit...")
