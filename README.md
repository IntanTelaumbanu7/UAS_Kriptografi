# 🔐 CryptoLearn
## Web Simulasi Algoritma Kriptografi Interaktif

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?style=for-the-badge&logo=bootstrap)
![HTML5](https://img.shields.io/badge/HTML5-orange?style=for-the-badge&logo=html5)
![CSS3](https://img.shields.io/badge/CSS3-blue?style=for-the-badge&logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-yellow?style=for-the-badge&logo=javascript)

</p>

---

## 📖 Tentang Project

**CryptoLearn** merupakan aplikasi web simulasi algoritma kriptografi yang dikembangkan sebagai media pembelajaran interaktif pada **Ujian Akhir Semester (UAS) Mata Kuliah Kriptografi**.

Aplikasi ini tidak hanya melakukan proses **enkripsi** dan **dekripsi**, tetapi juga menampilkan **langkah demi langkah (step-by-step)** bagaimana algoritma bekerja secara internal.

Seluruh algoritma diimplementasikan **secara manual menggunakan Python** tanpa menggunakan library kriptografi eksternal sehingga proses pembentukan key, transformasi data, substitusi, permutasi, hingga hasil akhir dapat dipelajari dengan lebih mudah.

---

# 🎯 Tujuan

Project ini dibuat untuk:

- 📚 Membantu proses pembelajaran kriptografi
- 🔍 Memahami proses internal setiap algoritma
- 🧮 Memverifikasi hasil perhitungan manual
- 💻 Menyediakan simulasi berbasis web yang interaktif
- 🎓 Memenuhi tugas UAS Mata Kuliah Kriptografi

---

# 🚀 Algoritma yang Diimplementasikan

## 🔐 Data Encryption Standard (DES)

Implementasi algoritma DES 64-bit lengkap dengan seluruh proses enkripsi dan dekripsi.

### Fitur

- Encrypt
- Decrypt
- PC-1
- Left Shift
- PC-2
- Generate 16 Subkey
- Initial Permutation
- Expansion
- XOR
- S-Box
- P-Box
- Swap
- Final Permutation
- Detail setiap ronde

---

## 🔐 Simplified DES (S-DES)

Implementasi algoritma S-DES sebagai penyederhanaan konsep DES.

### Fitur

- Encrypt
- Decrypt
- Key Generation
- P10
- LS-1
- LS-2
- P8
- Initial Permutation
- Round Function
- Swap
- Final Permutation
- Detail proses

---

## 🔐 Advanced Encryption Standard (AES-128)

Implementasi AES-128 sesuai standar dengan visualisasi setiap ronde.

### Fitur

- Encrypt
- Decrypt
- Key Expansion
- RotWord
- SubWord
- Rcon
- AddRoundKey
- SubBytes
- ShiftRows
- MixColumns
- Final Round
- State Matrix 4×4
- Detail setiap ronde

---

## 🔐 Simplified AES (S-AES)

Implementasi versi sederhana AES sebagai media pembelajaran.

### Fitur

- Encrypt
- Decrypt
- RotNib
- SubNib
- Key Expansion
- Round Key
- ShiftRows
- MixColumns
- AddRoundKey
- State Matrix 2×2

---

# ✨ Fitur Aplikasi

- ✅ Landing Page Modern
- ✅ Responsive Design
- ✅ Encrypt & Decrypt
- ✅ Validasi Input
- ✅ Tombol Reset
- ✅ Contoh Input
- ✅ Menampilkan Hasil Akhir
- ✅ Menampilkan Step-by-Step Penyelesaian
- ✅ Detail Setiap Round
- ✅ Visualisasi Key Expansion
- ✅ Implementasi Manual Tanpa Library Kriptografi

---

# 🖥️ Teknologi yang Digunakan

## Backend

- Python 3
- Flask

## Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap 5
- Jinja2

## Tools

- Visual Studio Code
- Git
- GitHub
- Vercel

---

# 📂 Struktur Project

```text
UAS/
│
├── app.py
├── requirements.txt
├── vercel.json
│
├── templates/
│   ├── base.html
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── custom.css
│   └── js/
│       └── custom.js
│
└── README.md
```

---

# ⚙️ Cara Menjalankan Project

## 1. Clone Repository

```bash
git clone https://github.com/username/cryptolearn.git
```

---

## 2. Masuk ke Folder

```bash
cd cryptolearn
```

---

## 3. Buat Virtual Environment

```bash
python -m venv venv
```

---

## 4. Aktifkan Virtual Environment

### Windows

```cmd
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 5. Install Dependency

```bash
pip install -r requirements.txt
```

---

## 6. Jalankan Flask

```bash
python app.py
```

---

## 7. Buka Browser

```
http://127.0.0.1:5000
```

---

# 🧪 Contoh Pengujian

## DES

```
Plaintext
0123456789ABCDEF

Key
133457799BBCDFF1
```

---

## S-DES

```
Plaintext
10101010

Key
1010000010
```

---

## AES-128

```
Plaintext
00112233445566778899AABBCCDDEEFF

Key
000102030405060708090A0B0C0D0E0F
```

---

## S-AES

```
Plaintext
0110111101101011

Key
1010011100111011
```

---

# 📷 Preview

Tambahkan screenshot aplikasi pada folder berikut agar README lebih menarik.

```text
screenshots/
│
├── home.png
├── des.png
├── sdes.png
├── aes.png
└── saes.png
```

Contoh:

```markdown
## Landing Page

![Home](screenshots/home.png)

## DES

![DES](screenshots/des.png)

## AES

![AES](screenshots/aes.png)
```

---

# 🎓 Implementasi

Project ini mengimplementasikan seluruh algoritma secara **manual**, sehingga pengguna dapat mempelajari setiap tahapan proses kriptografi.

Seluruh proses seperti:

- Pembentukan Key
- Key Expansion
- Permutasi
- Substitusi
- XOR
- Shift
- Mix Columns
- Round Function

ditampilkan secara rinci sehingga dapat dibandingkan dengan proses perhitungan manual pada mata kuliah Kriptografi.

---

# ☁️ Deployment

Project dapat dideploy menggunakan **Vercel**.

Langkah deployment:

1. Push project ke GitHub.
2. Login ke Vercel.
3. Import repository GitHub.
4. Pastikan file `requirements.txt` dan `vercel.json` tersedia.
5. Deploy project.

---

# 📋 Status Project

| Fitur | Status |
|-------|:------:|
| Landing Page | ✅ |
| DES | ✅ |
| S-DES | ✅ |
| AES-128 | ✅ |
| S-AES | ✅ |
| Encrypt | ✅ |
| Decrypt | ✅ |
| Step-by-Step | ✅ |
| Responsive UI | ✅ |
| Flask | ✅ |
| Manual Implementation | ✅ |

---

# 📁 Penjelasan File

| File | Deskripsi |
|------|-----------|
| `app.py` | Aplikasi utama Flask yang berisi route serta implementasi algoritma DES, S-DES, AES, dan S-AES |
| `templates/base.html` | Template dasar aplikasi |
| `templates/index.html` | Halaman utama simulasi |
| `static/css/custom.css` | Styling aplikasi |
| `static/js/custom.js` | Script JavaScript |
| `requirements.txt` | Daftar dependency Python |
| `vercel.json` | Konfigurasi deployment Vercel |

---

# 👩‍💻 Developer

**Intan Telaumbanua**

Program Studi **Teknik Informatika**

Semester **6**

Mata Kuliah **Kriptografi**

Tahun Akademik **2025/2026**

---

# 📌 Catatan

Project ini dikembangkan sebagai media pembelajaran algoritma kriptografi. Fokus utama aplikasi bukan hanya menghasilkan ciphertext atau plaintext, tetapi juga membantu pengguna memahami proses internal algoritma melalui visualisasi langkah demi langkah.

---

<p align="center">

### 🔐 Learn Cryptography by Understanding Every Step

Made with ❤️ using Python, Flask & Bootstrap

⭐ Don't forget to give this repository a star if you find it useful.

</p>