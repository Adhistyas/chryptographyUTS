import cv2
import pandas as pd
from skimage.metrics import peak_signal_noise_ratio
from encodeDecode import decode_message

image_path = "citraAsli.png"  # Ganti dengan path gambar asli
message = "Shirone Sharini Adhistyas"  # Pesan yang disisipkan

results = {  #buat dictionary untuk menyimpan hasil pengujian
    "Pengujian": ["LSB", "JPEG"],  #ada dua pengujian, LSB dan JPEG
    "PSNR (dB)": [ #menghitung PSNR antara citra asli dan citra hasil encoding
        peak_signal_noise_ratio(
            cv2.imread(image_path),
            cv2.imread("hasil/citraHasil.png"),
            data_range=255
        ),
        peak_signal_noise_ratio(
            cv2.imread(image_path),
            cv2.imread("hasil/compressed.jpg"),
            data_range=255
        ),
    ],
    "decode": [ #mengecek apakah pesan yang disisipkan berhasil didecode atau tidak
        "Berhasil" if decode_message("hasil/citraHasil.png") == message else "Gagal",
        "Berhasil" if decode_message("hasil/compressed.jpg") == message else "Gagal",
    ]
}

df = pd.DataFrame(results) #mengubah dictionary menjadi DataFrame pandas untuk mempermudah analisis dan penyimpanan data
print(df.round(3)) #menampilkan DataFrame dengan pembulatan angka jadi 3 angka di belakang koma

df.to_csv("hasil/hasil_pengukuran.csv", index=False) #menyimpan DataFrame ke file CSV dengan nama "hasil_pengukuran.csv" tanpa menyertakan index