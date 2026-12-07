import qrcode
import os
#from barcode.writer import ImageWrite
print("==================================")
print("WELCOME IN MY WEB")
print("==================================")
link = input("Masukkan Link yang akan ada buat qr = ")
data = link
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4)
qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill_color="black",back_color="white")
filename = "yaps.jpg"
img.save (filename)
os.startfile(filename)
print("Done")
