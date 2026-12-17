import cv2
import matplotlib.pyplot as plt

image_path = "citraAsli.png"  # Ganti dengan path gambar asli

original = cv2.imread(image_path) #baca gambar asli
encoded = cv2.imread("hasil/citraHasil.png") #baca gambar hasil

plt.hist(original[:,:,2].ravel(), bins=256, alpha=0.5, label="Asli") #
plt.hist(encoded[:,:,2].ravel(), bins=256, alpha=0.5, label="Stego")
#untuk menampilkan histogram dari channel merah (R) dari gambar asli dan gambar hasil steganografi. 
#ravel()buat ubah array 2D menjadi 1D, sehingga histogram dapat dihitung untuk semua nilai pixel dalam channel tersebut. 
#bins=256 buat bagi menjadi 256 bin (satu untuk setiap nilai intensitas pixel dari 0 hingga 255). 
#alpha=0.5 untuk mengatur transparansi dari histogram agar kedua histogram dapat terlihat bersamaan. 
#label untuk beri nama pada kedua histogram.

plt.title("Perbandingan Histogram") #buat judul histogram
plt.xlabel("Intensitas Pixel") #buat memberikan label sumbu x
plt.ylabel("Frekuensi") #buat memberikan label sumbu y
plt.legend() #untuk memberikan legenda untuk membedakan histogram asli dan stego
plt.show() #untuk menampilkan histogram yang telah dibuat di atas

#jika kedua histogram terlihat hampir identik, pesan rahasia tidak mudah dideteksi melalui analisis histogram sederhana