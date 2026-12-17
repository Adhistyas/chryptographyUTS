from PIL import Image

image_path = "citraAsli.png"  # ganti pake path gambar asli
output_path = "hasil/citraHasil.png" 

def encode_message(image_path, message, output_path):  #mendefinisikan fungsi dengan 3 parameter
    img = Image.open(image_path).convert("RGB")  #buka gambar dan mastiin format RGB
    encoded = img.copy() #membuat salinan gambar
    width, height = img.size #mengambil ukuran gambar
    message += "###END###" #tanda akhir
    binary_message = ''.join(format(ord(c), '08b') for c in message) #ubah pesan ke biner minimal 8 bit trus gabungin semua bitnya jadi satu string

    i = 0
    for y in range(height): 
        for x in range(width): #buat telusur setiap pixel di gambar berdasarkan koordinat x dan y
            if i < len(binary_message): #mastiin ada bit yang harus disisipin
                r, g, b = encoded.getpixel((x, y)) #ambil nilai RGB dari pixel di koordinat (x, y)
                encoded.putpixel((x, y), ((r & ~1) | int(binary_message[i]), g, b)) #ubah bit LSB dari nilai merah (R) dengan bit dari pesan biner
                i += 1 #mindahin ke bit berikutnya
            else:
                break #kalo gaada bit yang sisa, loop berenti

    encoded.save(output_path) #nyimpen gambar yang udah disisipin pesan ke path output
    print(f"Pesan sudah disisipkan di {output_path}") #penandaan kalo proses sisip pesan udah kelar

# Decode
def decode_message(image_path): #mendefinisikan fungsi decode_message dengan parameter image_path
    img = Image.open(image_path).convert("RGB") #buka gambar dan mastiin format RGB
    binary = "" #variabel untuk menyimpan pesan biner

    for y in range(img.height): #telusur setiap pixel di gambar
        for x in range(img.width): #ambil nilai RGB dari pixel di koordinat (x, y)
            r, g, b = img.getpixel((x, y)) 
            binary += str(r & 1) #ambil bit LSB dari nilai merah (R) dan gabungin ke string binary

    message = ""
    for i in range(0, len(binary), 8): #ambil 8 bit dari string binary buat diubah ke karakter
        message += chr(int(binary[i:i+8], 2)) #ubah 8 bit ke karakter ASCII dan gabungin ke string message
        if message.endswith("###END###"): #kalo pesan udah sampe tanda akhir, return pesan tanpa tanda akhir
            return message[:-9]

    return None #kalo ga nemu tanda akhir, return None

encode_message(image_path, "Shirone Sharini Adhistyas", output_path) #panggil fungsi encode_message buat nyisipin pesan ke gambar
print(decode_message(output_path)) #panggil fungsi decode_message buat ekstrak pesan dari gambar yang udah disisipin pesan