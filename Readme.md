# Sistem Pakar Diagnosa Penyakit Saluran Pernapasan

## Identitas
- **Nama**: Zaky Madilau Barus
- **NRP**: 3124600103
- **Mata Kuliah**: Praktikum Kecerdasan Buatan
- **Topik**: Expert System (Sistem Pakar)

---

## Deskripsi Program

Program ini adalah **sistem pakar** untuk mendiagnosis penyakit saluran pernapasan berdasarkan gejala yang dialami pasien. Sistem menggunakan metode **Forward Chaining** dengan pustaka **Experta** di Python, serta dilengkapi dengan **Certainty Factor** (pembobotan) untuk meningkatkan akurasi diagnosis.

### Penyakit yang Didiagnosis

| No | Penyakit | Gejala Khas |
|----|----------|--------------|
| 1 | Flu | Demam, batuk, pilek, sakit tenggorokan, lemas |
| 2 | Bronkitis | Demam, batuk berdahak, sesak napas, nyeri dada, lemas |
| 3 | COVID-19 | Demam tinggi, batuk kering, sesak napas, hilang penciuman, lemas |

---

## Kebutuhan Sistem

### Software
- Python 3.10 atau 3.11 (Python 3.13 memiliki kompatibilitas terbatas)
- Pustaka Experta

### Instalasi
# Install pustaka Experta
pip install experta

# Atau jika menggunakan Python 3.13 dengan virtual environment
py -3.10 -m venv venv_experta
venv_experta\Scripts\activate
pip install experta

## Cara Menjalankan 
python Tugas_2.py

## Alur Program
┌─────────────────────────────────────────────────────────────────┐
│                    ALUR PROGRAM                                  │
└─────────────────────────────────────────────────────────────────┘

START
  │
  ▼
┌─────────────────────────────────────────────────────────────────┐
│ 1. User memasukkan threshold (minimal persentase kecocokan)     │
│    Contoh: 80 (default)                                          │
└─────────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────────┐
│ 2. Sistem menanyakan 11 gejala ke user                          │
│    - Demam / Demam tinggi                                        │
│    - Batuk, jenis batuk (kering/berdahak)                       │
│    - Pilek, sakit tenggorokan, sesak napas                       │
│    - Lemas, nyeri dada, hilang penciuman                         │
└─────────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────────┐
│ 3. Jawaban user dikonversi menjadi fakta Experta                │
│    Contoh: Gejala(nama="demam")                                  │
└─────────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────────┐
│ 4. Engine Experta melakukan forward chaining                    │
│    - Mencocokkan fakta dengan aturan (@Rule)                    │
│    - Mengumpulkan bobot gejala yang terdeteksi                   │
└─────────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────────┐
│ 5. Sistem menghitung skor setiap penyakit                       │
│    Rumus: (bobot_didapat / bobot_maksimal) × 100%               │
└─────────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────────┐
│ 6. Sistem memfilter penyakit dengan skor ≥ threshold           │
└─────────────────────────────────────────────────────────────────┘
  │
  ▼
┌─────────────────────────────────────────────────────────────────┐
│ 7. Menampilkan hasil diagnosis:                                 │
│    - Nama penyakit                                               │
│    - Tingkat kecocokan (%)                                       │
│    - Saran tindak lanjut                                         │
└─────────────────────────────────────────────────────────────────┘
  │
  ▼
END

## Fungsi-fungsi Penting
### Definisi Fakta (Gejala)
class Gejala(Fact):
    """Fakta dasar untuk semua gejala dengan bobot"""
    pass

DEMAM = "demam"
DEMAM_TINGGI = "demam_tinggi"
BATUK = "batuk"
BATUK_KERING = "batuk_kering"
BATUK_BERDAHAK = "batuk_berdahak"
PILEK = "pilek"
SAKIT_TENGGOROKAN = "sakit_tenggorokan"
SESAK_NAPAS = "sesak_napas"
LEMAS = "lemas"
NYERI_DADA = "nyeri_dada"
HILANG_PENCIUMAN = "hilang_penciuman"

Tujuan: Merepresentasikan setiap gejala sebagai fakta yang dapat digunakan dalam aturan Experta.

### Basis Pengetahuan Bobot Penyakit
BOBOT_PENYAKIT = {
    "Flu": {
        DEMAM: 20,
        BATUK: 20,
        PILEK: 20,
        SAKIT_TENGGOROKAN: 20,
        LEMAS: 20
    },
    "Bronkitis": {
        DEMAM: 15,
        BATUK_BERDAHAK: 25,
        SESAK_NAPAS: 25,
        NYERI_DADA: 20,
        LEMAS: 15
    },
    "COVID-19": {
        DEMAM_TINGGI: 20,
        BATUK_KERING: 20,
        SESAK_NAPAS: 25,
        HILANG_PENCIUMAN: 20,
        LEMAS: 15
    }
}

Tujuan: Menyimpan bobot (certainty factor) setiap gejala terhadap masing-masing penyakit. Total bobot per penyakit = 100%.

### Engine dengan Aturan (Rule)
class DiagnosaPernapasan(KnowledgeEngine):
    
    def __init__(self):
        super().__init__()
        self.gejala_terdeteksi = {}  # Menyimpan bobot gejala yang terdeteksi
        self.hasil_diagnosa = {}     # Menyimpan skor setiap penyakit
    
    @Rule(Gejala(nama=DEMAM))
    def gejala_demam(self):
        self.gejala_terdeteksi[DEMAM] = 20
    
    @Rule(Gejala(nama=DEMAM_TINGGI))
    def gejala_demam_tinggi(self):
        self.gejala_terdeteksi[DEMAM_TINGGI] = 20
    
    @Rule(Gejala(nama=BATUK))
    def gejala_batuk(self):
        self.gejala_terdeteksi[BATUK] = 20
    
    @Rule(Gejala(nama=BATUK_KERING))
    def gejala_batuk_kering(self):
        self.gejala_terdeteksi[BATUK_KERING] = 20
    
    @Rule(Gejala(nama=BATUK_BERDAHAK))
    def gejala_batuk_berdahak(self):
        self.gejala_terdeteksi[BATUK_BERDAHAK] = 25
    
    @Rule(Gejala(nama=PILEK))
    def gejala_pilek(self):
        self.gejala_terdeteksi[PILEK] = 20
    
    @Rule(Gejala(nama=SAKIT_TENGGOROKAN))
    def gejala_sakit_tenggorokan(self):
        self.gejala_terdeteksi[SAKIT_TENGGOROKAN] = 20
    
    @Rule(Gejala(nama=SESAK_NAPAS))
    def gejala_sesak_napas(self):
        self.gejala_terdeteksi[SESAK_NAPAS] = 25
    
    @Rule(Gejala(nama=LEMAS))
    def gejala_lemas(self):
        self.gejala_terdeteksi[LEMAS] = 15
    
    @Rule(Gejala(nama=NYERI_DADA))
    def gejala_nyeri_dada(self):
        self.gejala_terdeteksi[NYERI_DADA] = 20
    
    @Rule(Gejala(nama=HILANG_PENCIUMAN))
    def gejala_hilang_penciuman(self):
        self.gejala_terdeteksi[HILANG_PENCIUMAN] = 20

Tujuan:

KnowledgeEngine adalah mesin inferensi Experta
@Rule adalah dekorator untuk aturan IF-THEN
Setiap aturan akan terpicu jika fakta yang sesuai ditemukan

###  Perhitungan Skor (Certainty Factor)
    def hitung_skor(self):
        """Menghitung skor setiap penyakit berdasarkan bobot gejala yang terdeteksi"""
        skor = {}
        
        for penyakit, bobot_gejala in BOBOT_PENYAKIT.items():
            total_bobot_maks = sum(bobot_gejala.values())
            total_bobot_didapat = 0
            
            for gejala, bobot_maks in bobot_gejala.items():
                if gejala in self.gejala_terdeteksi:
                    # Bobot didapat sesuai dengan bobot maks gejala
                    bobot_didapat = min(self.gejala_terdeteksi[gejala], bobot_maks)
                    total_bobot_didapat += bobot_didapat
            
            if total_bobot_maks > 0:
                persentase = (total_bobot_didapat / total_bobot_maks) * 100
            else:
                persentase = 0
            
            skor[penyakit] = round(persentase, 1)
        
        return skor

Tujuan: Menghitung persentase kecocokan setiap penyakit berdasarkan bobot gejala yang terdeteksi.

### Input User
def tanya_gejala():
    fakta_gejala = []
    
    jawab = input("Apakah Anda mengalami demam (suhu >38°C)? (y/n): ")
    if jawab in ['y', 'ya', 'yes']:
        fakta_gejala.append(Gejala(nama=DEMAM))

Tujuan: Mengumpulkan jawaban user dan mengkonversinya menjadi fakta Experta.

### Output Hasil
def tampilkan_hasil(skor, threshold=80):
    hasil = {p: s for p, s in skor.items() if s >= threshold}
    
    if not hasil:
        print("TIDAK ADA PENYAKIT YANG TERDETEKSI")
    else:
        for penyakit, skor in hasil.items():
            print(f"{penyakit} - Kecocokan: {skor}%")
            print(f"SARAN: {SARAN_PENYAKIT[penyakit]}")

Tujuan: Menampilkan hasil diagnosis yang telah difilter dengan threshold.

## Contoh Output
============================================================
SISTEM PAKAR DIAGNOSA PENYAKIT SALURAN PERNAPASAN
(Dengan Metode Pembobotan / Certainty Factor)
============================================================

Masukkan threshold (minimal persentase kecocokan, default 80): 70

Silakan jawab pertanyaan berikut dengan 'y' (ya) atau 'n' (tidak):

--- GEJALA UMUM ---
Apakah Anda mengalami demam (suhu >38°C)? (y/n): y
Apakah demam Anda tinggi (>39°C)? (y/n): n
  → Demam terdeteksi (bobot: 20)
Apakah Anda mengalami batuk? (y/n): y
  → Batuk terdeteksi (bobot: 20)
Apakah batuk Anda kering (tanpa dahak)? (y/n): y
  → Batuk kering terdeteksi (bobot: 20)
Apakah batuk Anda berdahak (dengan lendir)? (y/n): n

--- GEJALA LAINNYA ---
Apakah Anda mengalami pilek/hidung tersumbat? (y/n): n
Apakah Anda mengalami sakit tenggorokan? (y/n): n
Apakah Anda mengalami sesak napas? (y/n): y
  → Sesak napas terdeteksi (bobot: 25)
Apakah Anda merasa lemas/lelah? (y/n): y
  → Lemas terdeteksi (bobot: 15)
Apakah Anda mengalami nyeri dada? (y/n): n
Apakah Anda mengalami hilang penciuman? (y/n): y
  → Hilang penciuman terdeteksi (bobot: 20)

============================================================
PROSES DIAGNOSA (Forward Chaining + Certainty Factor)
============================================================

============================================================
HASIL DIAGNOSA
============================================================

--- DETAIL BOBOT PER PENYAKIT ---

▶ Flu
   Kecocokan: 40.0%
   Gejala: Demam (20%), Batuk (20%), Pilek (20%), Sakit Tenggorokan (20%), Lemas (15%)

▶ Bronkitis
   Kecocokan: 40.0%
   Gejala: Demam (15%), Batuk Berdahak (25%), Sesak Napas (25%), Nyeri Dada (20%), Lemas (15%)

▶ COVID-19
   Kecocokan: 75.0%
   Gejala: Demam Tinggi (20%), Batuk Kering (20%), Sesak Napas (25%), Hilang Penciuman (20%), Lemas (15%)

------------------------------------------------------------

✅ DITEMUKAN 1 KEMUNGKINAN PENYAKIT:

1. COVID-19
   Tingkat kecocokan: 75.0%

   📌 SARAN:
      🚨 ISOLASI MANDIRI segera! 🚨
      • Hubungi fasilitas kesehatan
      • Pantau saturasi oksigen
      • Jaga jarak dengan keluarga
      • Segera ke IGD jika sesak napas berat

============================================================

## Metode yang Digunakan
Metode	                    Keterangan
Forward Chaining	        Penalaran dari fakta(gejala) menuju kesimpulan (penyakit)
Certainty Factor (CF)	    Setiap gejala memiliki bobot untuk mengukur tingkat kepastian diagnosis
Threshold	                Minimal persentase kecocokan untuk menampilkan diagnosis (default 80%)
Rule-based System	        Menggunakan aturan IF-THEN yang didefinisikan dengan dekorator @Rule

## Struktur File
Tugas_2/
├── Tugas_2.py          # File program utama
└── README.md           # Dokumentasi program

## Referensi
.Pustaka Experta 
.Dokumentasi Python
.Ai

## Catatan Penting
Kompatibilitas Python: Program ini direkomendasikan berjalan pada Python 3.10 atau 3.11. Python 3.13 memiliki masalah kompatibilitas dengan library frozendict yang digunakan Experta.

Threshold: Nilai threshold dapat disesuaikan (0-100%). Semakin tinggi threshold, semakin sulit suatu penyakit terdeteksi.

Bobot: Total bobot setiap penyakit adalah 100%. Bobot didistribusikan berdasarkan tingkat kepentingan setiap gejala.

## Lisensi
Program ini dibuat untuk keperluan praktikum mata kuliah Kecerdasan Buatan.

Dibuat oleh: Zaky Madilau Barus (3124600103)
Tahun: 2026