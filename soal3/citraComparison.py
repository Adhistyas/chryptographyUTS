from PIL import Image
import matplotlib.pyplot as plt

image_path = "citraAsli.png"  # Ganti dengan path gambar asli

plt.figure(figsize=(10,4)) # Membuat figure dengan ukuran 10x4 inci

plt.subplot(1,2,1) #buat susunan 1 baris 2 kolom, dan pilih posisi pertama untuk menampilkan citra asli
plt.imshow(Image.open(image_path)) #nampilin gambar
plt.title("Citra Asli") #judul
plt.axis("off") #matiin axis/koordinat

plt.subplot(1,2,2) #buat susunan 1 baris 2 kolom, dan pilih posisi kedua untuk menampilkan citra hasil

plt.imshow(Image.open("hasil/citraHasil.png")) #nampilin gambar
plt.title("Citra Hasil LSB") #judul
plt.axis("off") #matiin axis/koordinat

plt.show() #tampilkan semua gambar yang udah diatur di atas