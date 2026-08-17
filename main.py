import qrcode
import os

data = input("Enter text or URL: ")

img = qrcode.make(data)
img.save("qr_code.png")

os.startfile("qr_code.png")

print("QR code generated successfully!")