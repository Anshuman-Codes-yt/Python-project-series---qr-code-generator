import qrcode
import PIL

upi_id=int(input("enter your upi_id: "))

qr_code='upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

qr=qrcode.make(qr_code)

qr.save("my qr_code.png")

qr.show()
