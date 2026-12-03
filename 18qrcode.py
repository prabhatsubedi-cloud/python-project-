import qrcode 
name = input("Enter your name")
img = qrcode.make(name)
type(img)  #qrcode.image.pil.pilImge
img.save(f"{name}.png")
