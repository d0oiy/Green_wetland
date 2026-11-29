# GREEN WETLAND — EXPLORE. LEARN. PROTECT.

> **Web-Based Interactive Learning Media for Wetland Ecosystems and Environmental Conservation**  
> *Dirancang khusus untuk pelajar Sekolah Menengah Pertama (SMP) di Indonesia dengan fokus ekosistem lahan basah Kalimantan Selatan.*

---

## 1. Tentang Green Wetland

**Green Wetland** adalah media pembelajaran digital interaktif berbasis web yang didedikasikan untuk mengenalkan ekosistem lahan basah nusantara, keanekaragaman flora dan fauna, jaring-jaring makanan, serta aksi nyata pelestarian lingkungan bagi generasi muda.

Melalui pendekatan eksploratif (*Explore. Learn. Protect.*), siswa diajak bertualang melintasi empat ekosistem lahan basah utama: **Lahan Gambut (*Peatland*)**, **Hutan Mangrove Estuari**, **Rawa Air Tawar (*Lebak & Monoton*)**, dan **Ekosistem Sungai Kalimantan**. Siswa dapat menguji pemahaman dengan kuis terstandarisasi, bermain *mini games* edukasi, menyelesaikan misi lingkungan di kehidupan nyata, serta mengumpulkan poin pengalaman (**XP**) dan **Lencana Kehormatan (*Badges*)**.

---

## 2. Fitur Utama Aplikasi

### A. Editorial Landing Page
- **Hero Section Alami:** Headline *"Discover the Beauty of Wetlands"* dengan ajakan aksi *"Mulai Eksplorasi"* dan *"Kenali Lahan Basah"*.
- **Eksplorasi 4 Ekosistem:** Gambut, Mangrove, Rawa Tawar, dan Sungai.
- **Galeri Spesies Unggulan:** Bekantan, Purun Danau, Pesut Mahakam, Teratai Merah, Pohon Galam, Pohon Bakau, dan Ikan Haruan.
- **Cuplikan Kurikulum & Aliran Energi:** Ringkasan materi SMP dan piramida trofik 4 tingkat.

### B. Sistem Autentikasi & Profil Siswa
- Registrasi siswa dengan data sekolah (nama sekolah, tingkat kelas 7/8/9, avatar satwa khas).
- Login dan Logout yang aman menggunakan Django Authentication bawaan.
- Dashboard siswa terlindungi dengan proteksi isolasi data personal.
- Halaman pengaturan profil untuk mengubah bio, kota asal, dan ekosistem favorit.

### C. Dashboard Siswa Terpersonalisasi
- Papan informasi level penjelajah (Level 1 hingga 5) dan *progress bar* menuju level berikutnya.
- Penghitung total saldo XP yang didukung transaksi basis data aktual (*XP Transactions*).
- Status penyelesaian 4 modul pembelajaran (% progres).
- Rekomendasi materi pelajaran berikutnya (*Recommended Next Lesson*).
- Showcase lencana (*Badges*) yang telah diraih vs lencana yang masih terkunci.
- Riwayat skor pengerjaan kuis dan catatan aktivitas XP terbaru.

### D. Wetland Academy (4 Modul Pembelajaran Terstruktur)
1. **Modul 1 — Mengenal Ekosistem Lahan Basah:** Pengertian Konvensi Ramsar, fungsi "Ginjal Bumi", spons air alami, dan 4 tipe lahan basah.
2. **Modul 2 — Mengenal Flora Lahan Basah:** Adaptasi tumbuhan hidrofit, jaringan aerenkim, lapisan lilin daun teratai, pohon galam tahan asam, dan anyaman purun.
3. **Modul 3 — Mengenal Fauna Lahan Basah:** Satwa endemik Bekantan, lumba-lumba air tawar Pesut Mahakam, organ pernapasan labirin ikan haruan, dan rantai makanan.
4. **Modul 4 — Pelestarian Ekosistem Lahan Basah:** Ancaman kebakaran gambut, kanalisasi, bahaya sampah plastik mikro, dan prinsip konservasi 3R (Rewetting, Revegetation, Revitalization).
*Setiap pelajaran dilengkapi pengantar, materi HTML terstruktur, fakta unik "Tahukah Kamu?", rangkuman poin penting, cek pemahaman interaktif langsung di halaman, serta tombol klaim XP.*

### E. Nature Explorer (Ensiklopedia Biodiversitas)
- Basis data ilmiah lengkap flora dan fauna lahan basah Kalimantan.
- Dilengkapi nama binomial (*scientific name*), nama daerah (Banjar/Dayak), foto/ikon SVG, morfologi fisik, peranan ekologis, status konservasi IUCN (CR, EN, VU, LC), dan tingkat trofik.
- Filter dinamis berdasarkan kategori (Flora/Fauna), habitat, dan pencarian kata kunci (*live search*).
- Halaman detail spesies dan habitat yang saling tertaut.

### F. Ecosystem Lab (Laboratorium Visualisasi Ekologi)
1. **Food Chain Explorer:** Visualisasi linear aliran rantai makanan dan hukum 10% transfer energi trofik (Produsen $\to$ Konsumen I $\to$ Konsumen II $\to$ Predator Puncak).
2. **Food Web Explorer:** Visualisasi jaring-jaring makanan interaktif antar-tingkatan trofik dengan rincian interaksi predasi dan perlindungan ekologis.
3. **Simulasi Keseimbangan Ekosistem:** Laboratorium dinamis dengan *slider* intensitas gangguan (0% hingga 100%) untuk skenario pencemaran air, kebakaran gambut, dan kepunahan predator puncak lengkap dengan analisis ilmiah.

### G. Eco Challenge (3 Mini Games Edukatif)
1. **Game 1 — Tebak Flora & Fauna:** Identifikasi spesies berdasarkan petunjuk morfologi dan habitat dengan umpan balik benar/salah instan.
2. **Game 2 — Pasangkan Habitat:** Mencocokkan organisme dengan habitat aslinya (Gambut, Mangrove, Rawa, Sungai).
3. **Game 3 — Susun Rantai Makanan:** Merangkai urutan tingkatan trofik yang tepat dari produsen ke pemangsa puncak.
*Skor dihitung secara akurat dan pemberian reward XP divalidasi di sisi server.*

### H. Knowledge Quiz (Kuis Pengetahuan Berbobot)
- Paket soal pilihan ganda dari seluruh 4 modul pembelajaran.
- Evaluasi skor mutlak di server (*server-side grading*) — tidak mempercayai kalkulasi klien.
- Halaman review hasil kuis lengkap dengan nilai persentase, status kelulusan (&ge;70%), kunci jawaban benar, dan pembahasan ilmiah setiap butir soal.
- Pencegahan eksploitasi reward ganda (*duplicate XP prevention*).

### I. Gamifikasi & Level Penjelajah
- **5 Tingkatan Level:**
  1. *Wetland Beginner* (0 – 199 XP)
  2. *Nature Explorer* (200 – 499 XP)
  3. *Eco Observer* (500 – 899 XP)
  4. *Wetland Guardian* (900 – 1399 XP)
  5. *Eco Champion* (1400+ XP)
- **6 Lencana Prestasi (Badges):**
  - `First Explorer`: Menyelesaikan aktivitas eksplorasi pertama.
  - `Flora Detective`: Mengidentifikasi tumbuhan rawa dan adaptasinya.
  - `Fauna Expert`: Menguasai pengetahuan satwa khas lahan basah.
  - `Ecosystem Master`: Menyelesaikan game rantai makanan & habitat.
  - `Conservation Hero`: Menyelesaikan modul pelestarian atau aksi Eco Mission.
  - `Quiz Champion`: Meraih nilai istimewa (&ge;80%) pada evaluasi kuis.

### J. Eco Mission (Tantangan Aksi Nyata)
- Misi lingkungan aplikatif: pengurangan plastik sekali pakai, perlindungan saluran air dari minyak jelantah, observasi tumbuhan air, dan kampanye peduli gambut.
- Formulir pelaporan aksi nyata dan refleksi belajar siswa dengan reward XP langsung ke profil.

---

## 3. Teknologi yang Digunakan

- **Backend:** Python 3.13, Django 6.1, Django ORM, Django Authentication, Django Forms, Django Admin.
- **Frontend:** Django Templates, HTML5, CSS3 kustom, JavaScript ES6+, Bootstrap 5, Lucide Icons.
- **Basis Data:** SQLite (default pengembangan) / Arsitektur kompatibel PostgreSQL untuk *production*.
- **Desain & Anti-Slop:** Berlandaskan pedoman `DESIGN.md` dengan palet warna natural:
  - *Forest Sage* (`#5D866C`) — Primer
  - *Earth Sand* (`#C2A68C`) — Sekunder
  - *Warm Beige* (`#E6D8C3`) — Permukaan / Surface
  - *Natural White* (`#F5F5F0`) — Latar Belakang / Canvas
  - *Wetland Charcoal* (`#1E2D24`) — Tipografi Kontras Tinggi

---

## 4. Struktur Proyek

```
green-wetland/
│
├── manage.py
├── requirements.txt
├── README.md
├── DESIGN.md
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/
│   ├── core/                  # Landing page, tentang, pencarian global
│   ├── accounts/              # CustomUser, profil siswa, login, dashboard
│   ├── learning/              # Modul pembelajaran & pelajaran interaktif
│   ├── explorer/              # Ensiklopedia flora, fauna, habitat
│   ├── ecosystem/             # Laboratorium rantai makanan, jaring makanan, simulasi
│   ├── games/                 # Eco Challenge mini games
│   ├── quizzes/               # Bank soal, pengerjaan kuis, review pembahasan
│   ├── gamification/          # Level, XP transaction, sistem lencana
│   └── missions/              # Tantangan aksi nyata konservasi lingkungan
│
├── templates/
│   ├── base.html              # Template induk responsif dengan navbar & footer
│   ├── core/
│   ├── accounts/
│   ├── learning/
│   ├── explorer/
│   ├── ecosystem/
│   ├── games/
│   ├── quizzes/
│   ├── gamification/
│   └── missions/
│
└── static/
    ├── css/
    │   └── style.css          # Desain sistem Green Wetland
    └── js/
        └── main.js            # Inisialisasi ikon Lucide & CSRF helper
```

---

## 5. Panduan Instalasi & Eksekusi

Jalankan perintah berikut di terminal (Windows PowerShell):

### 1. Buat dan Aktifkan Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Instalasi Dependensi
```powershell
pip install -r requirements.txt
```

### 3. Migrasi Basis Data
```powershell
python manage.py migrate
```

### 4. Semai Data Edukasi Awal (Initial Seed Data)
Perintah ini akan menyemai 4 modul belajar, materi terstruktur, flora & fauna khas, kuis, 3 mini-games, skenario laboratorium, lencana, dan misi lingkungan secara otomatis:
```powershell
python manage.py seed_data
```

### 5. Buat Akun Superuser (Opsional)
```powershell
python manage.py createsuperuser
```

### 6. Jalankan Server Pengembangan
```powershell
python manage.py runserver
```

Buka peramban (browser) di alamat: **`http://127.0.0.1:8000/`**

---

## 6. Akun Demo untuk Pengujian Cepat

Aplikasi telah disiapkan dengan akun siap pakai:

| Tipe Akun | Username | Password | Deskripsi |
|---|---|---|---|
| **Administrator / Guru** | `admin` | `admin123456` | Akses penuh ke Django Admin (`/admin/`) dan seluruh konten. |
| **Siswa Demo** | `siswa` | `siswa123456` | Siswa SMP kelas 8 dengan akses ke Dashboard, Kuis, Game, dan Misi. |

*Anda juga dapat mendaftarkan akun siswa baru melalui tombol **Daftar Siswa** di halaman utama.*

---

## 7. Menjalankan Pengujian Otomatis (Automated Tests)

Jalankan rangkaian tes Django untuk memverifikasi autentikasi, kalkulasi kuis, anti-duplikasi XP, tingkatan level, dan mini games:
```powershell
python manage.py test
```

Hasil pengujian:
```text
Ran 12 tests in 14.8s
OK (0 failures, 0 errors)
```

---

## 8. Lisensi & Hak Cipta

&copy; 2026 **GREEN WETLAND** — *Explore. Learn. Protect.*  
Didedikasikan untuk pendidikan lingkungan hidup dan konservasi lahan basah Indonesia.
