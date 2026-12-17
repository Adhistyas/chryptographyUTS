from PIL import Image
from encodeDecode import decode_message

image_path = "citraAsli.png"  # Ganti dengan path gambar asli

Image.open("hasil/citraHasil.png").save("hasil/compressed.jpg", quality=90) #buka dan menyimpan gambar hasil kompresi
print("Pesan setelah dikompresi:", decode_message("hasil/compressed.jpg")) #menampilkan pesan yang tersembunyi dalam gambar kompresi
###Kalo PSNR tinggi, berarti kualitas citra hasil encoding mendekati citra asli.
###kalo PSNR rendah, berarti kualitas citra hasil encoding jauh dari citra asli dan menghasilkan output none artinya metode LSB yang digunakan memiliki ketahanan yang rendah terhadap kompresi JPEG.