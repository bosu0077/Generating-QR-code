import qrcode

upi_id =input ("Enter your UPI ID=")

phonepe_url =f'upi://pay?pa{upi_id}&pn=Recipient%20Name&mc=1234'
googlepy_url =f'upi://pay?pa{upi_id}&pn=Recipient%20Name&mc=1234'
navipy_url =f'upi://pay?pa{upi_id}&pn=Recipient%20Name&mc=1234'

phonepe_qr = qrcode.make(phonepe_url)
googlepy_qr = qrcode.make(googlepy_url)
navipy_qr = qrcode.make(navipy_url)

#save the qr code to image
phonepe_qr.save('phonepe_qr.png')
googlepy_qr.save('googlepy_qr.png')
navipy_qr.save('navipy_qr.png')

phonepe_qr.show()
googlepy_qr.show()
navipy_qr.show()