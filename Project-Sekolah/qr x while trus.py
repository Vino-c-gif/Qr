import qrcode
import os
print("==================================")
print("WELCOME IN MY WEB")
print("==================================")
while True:
    link = input("Masukkan Link yang akan ada buat qr = ")
    data = link
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    filename = "poin.jpg"
    img.save(filename)
    os.startfile(filename)
    print("Done")
    test=input('y/t= ')
    if test == "y":
        print("gow")
    else:
        break


