import qrcode 

upi_id = input("Enter your UPI ID: ")  

phonepay_url = f"upi://pay?pa={upi_id}&pn=Your%20Name&cu=INR"
googlepay_url = f"upi://pay?pa={upi_id}&pn=Your%20Name&cu=INR"
pytm_url = f"upi://pay?pa={upi_id}&pn=Your%20Name&cu=INR"

phonepay_qr = qrcode.make(phonepay_url)
googlepay_qr = qrcode.make(googlepay_url)   
pytm_qr = qrcode.make(pytm_url)

# Save QR codes to files and show them
phonepay_qr.save("phonepay_qr.png")
phonepay_qr.show()

googlepay_qr.save("googlepay_qr.png")
googlepay_qr.show()

pytm_qr.save("pytm_qr.png")
pytm_qr.show()

print("QR codes saved and displayed successfully!")
print("- phonepay_qr.png")
print("- googlepay_qr.png")
print("- pytm_qr.png")  