# UTS Kriptografi dan Steganografi (Soal 2, 3, dan 4)

Repositori ini berisi implementasi untuk **Soal 2**, **Soal 3**, dan **Soal 4** menggunakan Python.
Untuk **Soal 2** dan **Soal 4**, tersedia dua format file:
- **`.py`** — untuk dijalankan langsung secara lokal lewat terminal / IDE dengan `python3`.
- **`.ipynb`** — untuk dibuka dan dijalankan di Google Colab (atau Jupyter).

---

## Apa yang Digunakan (Tools & Library)

- **Bahasa & Runtime**: Python 3 (diuji pada Python 3.9+)
- **Runner**:
  - Terminal / IDE (`python3`) untuk semua file `.py`
  - Google Colab / Jupyter untuk file `.ipynb`
- **Library Python**:
  - **Soal 2**: `cryptography` (AES-GCM), ditambah modul bawaan Python (`collections`, `string`, `os`, `textwrap`)
  - **Soal 3**: `pillow` (`PIL`), `opencv-python` (`cv2`), `scikit-image` (`skimage.metrics`), `pandas`, `matplotlib`
  - **Soal 4**: `cryptography` (`PBKDF2HMAC`, `AESGCM`, `hashes`, `InvalidTag`), ditambah modul bawaan Python (`os`, `getpass`, `dataclasses`)

---

## Cara Menjalankan

Jika ingin menjalankan secara lokal di IDE / terminal dari awal:

1. **Clone repositori dan masuk ke foldernya**:
   ```bash
   git clone https://github.com/Adhistyas/chryptographyUTS.git
   cd chryptographyUTS
   ```
2. **Buat dan aktifkan virtual environment** (disarankan agar dependensi terisolasi):
   - **macOS / Linux**:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
3. **Install semua library yang dibutuhkan**:
   ```bash
   pip install --upgrade pip
   pip install cryptography pillow opencv-python scikit-image pandas matplotlib
   ```
   *(Tambahkan `ipykernel jupyter` jika juga ingin menjalankan `.ipynb` langsung di IDE lokal).*
4. **Pastikan file aset & folder output Soal 3 tersedia**:
   - File `soal3/citraAsli.png` dan folder `soal3/hasil/` harus ada.
   - Semua skrip di `soal3/` menggunakan *path relatif* (seperti `citraAsli.png` dan `hasil/citraHasil.png`), sehingga **wajib dijalankan dari dalam folder `soal3/`**.

---

## Cara Menjalankan dan Menjalankan Ulang Setiap Soal

### Soal 2 — Vigenère Cipher, Analisis Frekuensi, dan AES-GCM
File: `soal2/vignere_2.py` (lokal) atau `soal2/vignere_2.ipynb` (Google Colab)

- **Isi**: Implementasi enkripsi/dekripsi Vigenère Cipher, analisis frekuensi karakter, serta perbandingan dengan AES-GCM.
- **Cara menjalankan & menjalankan ulang (Lokal / IDE)**:
  ```bash
  python3 soal2/vignere_2.py
  ```
- **Cara menjalankan & menjalankan ulang (Google Colab)**:
  Upload/buka `soal2/vignere_2.ipynb` di Google Colab lalu pilih **Runtime → Run all** (atau **Restart session and run all** untuk mengulang).

---

### Soal 3 — Steganografi LSB dan Evaluasi Citra
Folder: `soal3/`

- **Isi**: Penyisipan & ekstraksi pesan dengan metode LSB (*Least Significant Bit*), uji ketahanan terhadap kompresi JPEG, perhitungan PSNR, pembuatan tabel CSV, serta visualisasi citra dan histogram.
- **Cara menjalankan** (masuk ke folder `soal3/` terlebih dahulu):
  ```bash
  cd soal3
  ```
  Jalankan berurutan agar file output tersedia untuk tahap berikutnya:
  1. **Encode & Decode LSB** (menghasilkan `hasil/citraHasil.png`):
     ```bash
     python3 encodeDecode.py
     ```
  2. **Visualisasi Perbandingan Citra** (membuka jendela grafik `matplotlib`):
     ```bash
     python3 citraComparison.py
     ```
  3. **Uji PSNR**:
     ```bash
     python3 ujiPsnr.py
     ```
  4. **Uji Kompresi JPEG** (menghasilkan `hasil/compressed.jpg` dan menguji decode):
     ```bash
     python3 ujiKompresi.py
     ```
  5. **Visualisasi Histogram Channel Merah (R)** (membuka jendela grafik `matplotlib`):
     ```bash
     python3 histogram.py
     ```
  6. **Buat Tabel Hasil Pengukuran** (mencetak tabel dan menyimpan `hasil/hasil_pengukuran.csv`):
     ```bash
     python3 tabel.py
     ```

- **Cara menjalankan ulang**:
  - File di `soal3/hasil/` akan otomatis tertimpa saat skrip dijalankan ulang.
  - Jika ingin mengulang dari kondisi bersih, hapus isi `soal3/hasil/` terlebih dahulu lalu jalankan kembali langkah 1–6 dari dalam folder `soal3/`:
    ```bash
    cd soal3
    rm -f hasil/citraHasil.png hasil/compressed.jpg hasil/hasil_pengukuran.csv
    python3 encodeDecode.py
    python3 citraComparison.py
    python3 ujiPsnr.py
    python3 ujiKompresi.py
    python3 histogram.py
    python3 tabel.py
    ```

---

### Soal 4 — Manajemen Kunci dan Integritas Pesan
File: `soal4/Manajemen_Kunci_dan_Integritas_Pesan_4.py` (lokal) atau `soal4/Manajemen_Kunci_dan_Integritas_Pesan_4.ipynb` (Google Colab)

- **Isi**: Derivasi kunci berbasis password menggunakan `PBKDF2HMAC`, enkripsi terautentikasi `AESGCM`, pengujian deteksi manipulasi pesan (*tampering* / `InvalidTag`), dan rotasi password.
- **Catatan penting**: Program menggunakan `getpass()`, sehingga akan meminta input password secara interaktif di terminal/prompt saat dijalankan.
- **Cara menjalankan & menjalankan ulang (Lokal / IDE)**:
  ```bash
  python3 soal4/Manajemen_Kunci_dan_Integritas_Pesan_4.py
  ```
  Masukkan password ketika diminta oleh prompt.
- **Cara menjalankan & menjalankan ulang (Google Colab)**:
  Upload/buka `soal4/Manajemen_Kunci_dan_Integritas_Pesan_4.ipynb` di Google Colab, pilih **Runtime → Run all** (atau **Restart session and run all**), lalu isi prompt password yang muncul.
