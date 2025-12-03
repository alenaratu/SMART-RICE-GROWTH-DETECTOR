# ===========================
#   FUNGSI & PROSEDUR
# ===========================

# Fungsi menganalisis kelembapan tanah
def analisis_kelembapan_tanah(soil):
    if soil < 30:
        analisis = "Tanah sangat kering → perlu irigasi."
        ideal = "Ideal: kelembapan 40–60% (naikkan dari kondisi sekarang)."
        cara = "Tingkatkan kelembapan: tambah irigasi, kurangi paparan matahari, atau gunakan mulsa."
        return analisis, ideal, cara
    elif 30 <= soil < 60:
        return "Kelembapan tanah normal.", "Sudah ideal.", "Tidak perlu tindakan."
    else:
        analisis = "Tanah terlalu basah → kurangi irigasi."
        ideal = "Ideal: kelembapan 40–60% (turunkan dari kondisi sekarang)."
        cara = "Turunkan kelembapan: hentikan irigasi sementara atau perbaiki drainase."
        return analisis, ideal, cara
# Fungsi menganalisis suhu
def analisis_suhu(suhu):
    if suhu < 20:
        analisis = "Suhu terlalu rendah untuk pertumbuhan optimal."
        ideal = "Ideal: 25–30°C (naikkan suhu)."
        cara = "Tingkatkan suhu: kurangi naungan, gunakan penutup plastik (greenhouse), atau pilih waktu tanam yang lebih hangat."
        return analisis, ideal, cara
    elif 20 <= suhu <= 34:
        return "Suhu ideal untuk pertumbuhan padi.", "Sudah ideal.", "Tidak perlu tindakan."
    else:
        analisis = "Suhu terlalu tinggi → risiko stres panas."
        ideal = "Ideal: 25–30°C (turunkan suhu)."
        cara = "Turunkan suhu: penyiraman tambahan, naungan sementara, atau tanam varietas tahan panas."
        return analisis, ideal, cara
    
# Fungsi menganalisis pH
def analisis_ph(ph):
    if ph < 5.5:
        analisis = "pH terlalu asam → perlu pengapuran."
        ideal = "Ideal: 6.0–7.0 (naikkan pH)."
        cara = "Tingkatkan pH: tambahkan kapur pertanian (dolomit/kapur kalsit)."
        return analisis, ideal, cara
    elif 5.5 <= ph <= 7:
        return "pH ideal.", "Sudah ideal.", "Tidak perlu tindakan."
    else:
        analisis = "pH terlalu basa → perlu penyesuaian."
        ideal = "Ideal: 6.0–7.0 (turunkan pH)."
        cara = "Turunkan pH: tambahkan bahan organik asam seperti kompos, pupuk kandang, atau belerang."
        return analisis, ideal, cara

# Fungsi menganalisis warna daun
def analisis_warna_daun(warna):
    if warna.lower() == "kuning":
        analisis = "Daun menunjukkan gejala kekurangan nitrogen."
        ideal = "Ideal: daun hijau."
        cara = "tambahkan pupuk nitrogen (urea atau NPK tinggi N)."
        return analisis, ideal, cara
    elif warna.lower() == "hijau":
        return "Daun sehat.", "Sudah ideal.", "Tidak perlu tindakan."
    else:
        return "Warna daun tidak dikenali.", "Tidak ada rekomendasi.", "Tidak ada tindakan."

# Fungsi menganalisis fase pertumbuhan
def identifikasi_fase(tinggi):
    if tinggi < 20:
        return "Fase pertumbuhan: seedling (semai).", "Ideal: tinggi < 20 cm sesuai fase.", "Tidak perlu tindakan."
    elif 20 <= tinggi < 50:
        return "Fase pertumbuhan: anakan (tillering).", "Ideal: tinggi 20–50 cm sesuai fase.", "Pastikan nutrisi cukup untuk mendukung pertumbuhan anakan."
    elif 50 <= tinggi < 80:
        return "Fase pertumbuhan: pembentukan malai (panicle initiation).", "Ideal: tinggi 50–80 cm sesuai fase.", "Pastikan kebutuhan air dan nitrogen terpenuhi."
    else:
        return "Fase pertumbuhan: heading / flowering.", "Ideal: tinggi > 80 cm sesuai fase.", "Jaga kestabilan air dan hindari stres panas."


# ===========================
#       PROGRAM UTAMA
# ===========================

print("=== SISTEM PEMANTAUAN PERTUMBUHAN PADI ===")

# array nama sensor
data_sensor = ["Kelembapan Tanah (%)", "Suhu (°C)", "pH Air", "Tinggi Tanaman (cm)", "Warna Daun(kuning/hijau)"]

# array untuk menyimpan input 
input_user = [None] * len(data_sensor)

# Looping pengisian data
for i in range(len(data_sensor)):
    nilai = input(f"Masukkan {data_sensor[i]}: ")
    input_user[i] = nilai     

# konversi tipe data sensor
soil = float(input_user[0])
suhu = float(input_user[1])
ph = float(input_user[2])
tinggi = float(input_user[3])
warna = input_user[4]

print("\n=== HASIL ANALISIS OTOMATIS ===")

# Memberi hasil analisis kepada petani dan memberikan rekomendasi tindakan
# Kelembapan
hasil, ideal, cara = analisis_kelembapan_tanah(soil)
print(hasil)
print("Rekomendasi", ideal)
print("Cara memperbaiki:", cara, "\n")

# Suhu
hasil, ideal, cara = analisis_suhu(suhu)
print(hasil)
print("Rekomendasi", ideal)
print("Cara memperbaiki:", cara, "\n")

# pH
hasil, ideal, cara = analisis_ph(ph)
print(hasil)
print("Rekomendasi", ideal)
print("Cara memperbaiki:", cara, "\n")

# Warna daun
hasil, ideal, cara = analisis_warna_daun(warna)
print(hasil)
print("Rekomendasi", ideal)
print("Cara memperbaiki:", cara, "\n")

# Fase pertumbuhan
hasil, ideal, cara = identifikasi_fase(tinggi)
print(hasil)
print("Rekomendasi", ideal)
print( cara, "\n")

print("=== REKOMENDASI SISTEM DIKIRIM KE PETANI ===")
print("Data berhasil dianalisis dan disimpan.")