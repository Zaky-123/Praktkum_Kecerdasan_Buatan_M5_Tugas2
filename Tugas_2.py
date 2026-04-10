"""
Sistem Pakar Diagnosa Penyakit Saluran Pernapasan
Tugas Praktikum 2 - Experta dengan Metode Pembobotan (Certainty Factor)

Penyakit:
1. Flu
2. Bronkitis
3. COVID-19

Metode: Forward Chaining + Certainty Factor (Bobot Parsial)
"""

from experta import *

# ============================================
# FAKTA (Gejala yang dimasukkan user)
# ============================================

class Gejala(Fact):
    """Fakta dasar untuk semua gejala dengan bobot"""
    pass

# Definisi gejala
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

# ============================================
# ATURAN DENGAN BOBOT (Certainty Factor)
# Setiap gejala memiliki bobot terhadap penyakit
# ============================================

# Bobot gejala untuk setiap penyakit (dalam persen)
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

# Saran untuk setiap penyakit
SARAN_PENYAKIT = {
    "Flu": "• Istirahat cukup\n• Minum air hangat\n• Konsumsi vitamin C\n• Gunakan masker agar tidak menular",
    "Bronkitis": "• Istirahat total\n• Hindari asap rokok\n• Minum air putih hangat\n• Gunakan humidifier\n• Segera ke dokter jika sesak napas memburuk",
    "COVID-19": "🚨 ISOLASI MANDIRI segera! 🚨\n• Hubungi fasilitas kesehatan\n• Pantau saturasi oksigen\n• Jaga jarak dengan keluarga\n• Segera ke IGD jika sesak napas berat"
}


# ============================================
# ENGINE DENGAN FORWARD CHAINING + BOBOT
# ============================================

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


# ============================================
# FUNGSI INPUT DARI USER
# ============================================

def tanya_gejala():
    """Menanyakan gejala ke user dan mengembalikan daftar fakta"""
    
    print("\n" + "="*60)
    print("SISTEM PAKAR DIAGNOSA PENYAKIT SALURAN PERNAPASAN")
    print("(Dengan Metode Pembobotan / Certainty Factor)")
    print("="*60)
    print("\nSilakan jawab pertanyaan berikut dengan 'y' (ya) atau 'n' (tidak):\n")
    
    fakta_gejala = []
    
    # Pertanyaan gejala
    print("--- GEJALA UMUM ---")
    
    # Demam
    jawab = input("Apakah Anda mengalami demam (suhu >38°C)? (y/n): ").lower()
    if jawab in ['y', 'ya', 'yes']:
        # Tanya apakah demam tinggi
        jawab2 = input("Apakah demam Anda tinggi (>39°C)? (y/n): ").lower()
        if jawab2 in ['y', 'ya', 'yes']:
            fakta_gejala.append(Gejala(nama=DEMAM_TINGGI))
            print("  → Demam tinggi terdeteksi (bobot: 20)")
        else:
            fakta_gejala.append(Gejala(nama=DEMAM))
            print("  → Demam terdeteksi (bobot: 20)")
    
    # Batuk
    batuk = input("Apakah Anda mengalami batuk? (y/n): ").lower() in ['y', 'ya', 'yes']
    if batuk:
        fakta_gejala.append(Gejala(nama=BATUK))
        print("  → Batuk terdeteksi (bobot: 20)")
        
        # Tanya jenis batuk
        jenis_batuk = input("Apakah batuk Anda kering (tanpa dahak)? (y/n): ").lower()
        if jenis_batuk in ['y', 'ya', 'yes']:
            fakta_gejala.append(Gejala(nama=BATUK_KERING))
            print("  → Batuk kering terdeteksi (bobot: 20)")
        
        jenis_batuk2 = input("Apakah batuk Anda berdahak (dengan lendir)? (y/n): ").lower()
        if jenis_batuk2 in ['y', 'ya', 'yes']:
            fakta_gejala.append(Gejala(nama=BATUK_BERDAHAK))
            print("  → Batuk berdahak terdeteksi (bobot: 25)")
    
    print("\n--- GEJALA LAINNYA ---")
    
    if input("Apakah Anda mengalami pilek/hidung tersumbat? (y/n): ").lower() in ['y', 'ya', 'yes']:
        fakta_gejala.append(Gejala(nama=PILEK))
        print("  → Pilek terdeteksi (bobot: 20)")
    
    if input("Apakah Anda mengalami sakit tenggorokan? (y/n): ").lower() in ['y', 'ya', 'yes']:
        fakta_gejala.append(Gejala(nama=SAKIT_TENGGOROKAN))
        print("  → Sakit tenggorokan terdeteksi (bobot: 20)")
    
    if input("Apakah Anda mengalami sesak napas? (y/n): ").lower() in ['y', 'ya', 'yes']:
        fakta_gejala.append(Gejala(nama=SESAK_NAPAS))
        print("  → Sesak napas terdeteksi (bobot: 25)")
    
    if input("Apakah Anda merasa lemas/lelah? (y/n): ").lower() in ['y', 'ya', 'yes']:
        fakta_gejala.append(Gejala(nama=LEMAS))
        print("  → Lemas terdeteksi (bobot: 15)")
    
    if input("Apakah Anda mengalami nyeri dada? (y/n): ").lower() in ['y', 'ya', 'yes']:
        fakta_gejala.append(Gejala(nama=NYERI_DADA))
        print("  → Nyeri dada terdeteksi (bobot: 20)")
    
    if input("Apakah Anda mengalami hilang penciuman (tidak bisa mencium bau)? (y/n): ").lower() in ['y', 'ya', 'yes']:
        fakta_gejala.append(Gejala(nama=HILANG_PENCIUMAN))
        print("  → Hilang penciuman terdeteksi (bobot: 20)")
    
    return fakta_gejala


def tampilkan_hasil(skor, threshold=80):
    """Menampilkan hasil diagnosis berdasarkan skor"""
    print("\n" + "="*60)
    print("HASIL DIAGNOSA")
    print("="*60)
    
    # Filter berdasarkan threshold
    hasil = {p: s for p, s in skor.items() if s >= threshold}
    
    # Urutkan berdasarkan skor tertinggi
    hasil_terurut = sorted(hasil.items(), key=lambda x: x[1], reverse=True)
    
    # Tampilkan detail bobot setiap penyakit
    print("\n--- DETAIL BOBOT PER PENYAKIT ---")
    for penyakit, bobot_gejala in BOBOT_PENYAKIT.items():
        print(f"\n▶ {penyakit}")
        total_bobot_maks = sum(bobot_gejala.values())
        total_bobot_didapat = 0
        
        for gejala, bobot_maks in bobot_gejala.items():
            # Cari bobot yang didapat dari gejala terdeteksi
            bobot_didapat = 0
            for g in skor.keys():
                # Simulasi: kita sudah punya skor akhir, ini hanya untuk detail
                pass
        
        # Ambil skor dari hasil perhitungan
        skor_penyakit = skor.get(penyakit, 0)
        print(f"   Kecocokan: {skor_penyakit}%")
        
        # Tampilkan gejala yang diperlukan
        gejala_list = []
        for gejala in bobot_gejala.keys():
            gejala_nama = gejala.replace("_", " ").title()
            gejala_list.append(f"{gejala_nama} ({bobot_gejala[gejala]}%)")
        print(f"   Gejala yang diperlukan: {', '.join(gejala_list)}")
    
    print("\n" + "-"*60)
    
    if not hasil_terurut:
        print("\n TIDAK ADA PENYAKIT YANG TERDETEKSI")
        print("\nKemungkinan:")
        print("  - Gejala yang Anda alami tidak cukup spesifik")
        print("  - Tingkat kecocokan di bawah threshold")
        print(f"  - Threshold saat ini: {threshold}%")
        print("\n SARAN: Konsultasikan ke dokter untuk pemeriksaan lebih lanjut.")
    else:
        print(f"\n DITEMUKAN {len(hasil_terurut)} KEMUNGKINAN PENYAKIT:\n")
        for i, (penyakit, skor) in enumerate(hasil_terurut, 1):
            print(f"{i}. {penyakit}")
            print(f"   Tingkat kecocokan: {skor}%")
            print(f"\n    SARAN:")
            for saran in SARAN_PENYAKIT[penyakit].split('\n'):
                print(f"      {saran}")
            print()
    
    print("="*60)


# ============================================
# FUNGSI UTAMA
# ============================================

def main():
    # Input threshold dari user
    while True:
        try:
            threshold_input = input("\nMasukkan threshold (minimal persentase kecocokan, default 80): ").strip()
            threshold = int(threshold_input) if threshold_input else 80
            if 0 <= threshold <= 100:
                break
            else:
                print("Threshold harus antara 0-100")
        except ValueError:
            print("Masukkan angka yang valid")
    
    # Langkah 1: Tanya gejala ke user
    fakta_gejala = tanya_gejala()
    
    # Langkah 2: Inisialisasi engine Experta
    engine = DiagnosaPernapasan()
    engine.reset()
    
    # Langkah 3: Masukkan fakta gejala
    for gejala in fakta_gejala:
        engine.declare(gejala)
    
    # Langkah 4: Jalankan forward chaining
    print("\n" + "="*60)
    print("PROSES DIAGNOSA (Forward Chaining + Certainty Factor)")
    print("="*60)
    engine.run()
    
    # Langkah 5: Hitung skor penyakit
    skor = engine.hitung_skor()
    
    # Langkah 6: Tampilkan hasil
    tampilkan_hasil(skor, threshold)


# Jalankan program
if __name__ == "__main__":
    main()