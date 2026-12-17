import cv2
from skimage.metrics import peak_signal_noise_ratio
    
image_path = "citraAsli.png"  # Ganti dengan path gambar asli

original = cv2.imread(image_path) #baca gambar asli
encoded = cv2.imread("hasil/citraHasil.png") #baca gambar hasil

PSNR = peak_signal_noise_ratio(original, encoded, data_range=255) #menghitung PSNR
print(f"PSNR: {PSNR:.2f} dB") #menampilkan hasil PSNR

##Kalo PSNR tinggi, berarti kualitas citra hasil encoding mendekati citra asli.
##kalo PSNR rendah, berarti kualitas citra hasil encoding jauh dari citra asli.