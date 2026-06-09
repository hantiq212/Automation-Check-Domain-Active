## 🚀 Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/username/domain-status-checker.git

cd domain-status-checker
```

---

### 2. Buat Virtual Environment

Disarankan menggunakan Virtual Environment agar dependency project tidak bentrok dengan package bawaan sistem Linux.

```bash
python3 -m venv venv
```

Aktifkan Virtual Environment:

#### Linux / macOS

```bash
source venv/bin/activate
```

#### Windows

```powershell
venv\Scripts\activate
```

Jika berhasil, prompt terminal akan berubah menjadi:

```text
(venv) user@host:~/domain-status-checker$
```

---

### 3. Install Dependency

Upgrade pip terlebih dahulu:

```bash
pip install --upgrade pip
```

Install seluruh dependency:

```bash
pip install -r requirements.txt
```

---

### 4. Install Browser Chromium

Playwright membutuhkan browser Chromium untuk melakukan pengecekan website.

```bash
playwright install chromium
```

Untuk Linux Server minimal (Debian, Ubuntu Server, VPS, dll.):

```bash
playwright install-deps chromium
```

atau

```bash
sudo playwright install-deps chromium
```

---

### 5. Verifikasi Instalasi

Pastikan Playwright yang digunakan berasal dari Virtual Environment:

```bash
python -c "import playwright; print(playwright.__file__)"
```

Output yang benar akan mengarah ke folder `venv`, misalnya:

```text
/home/user/domain-status-checker/venv/lib/python3.13/site-packages/playwright/__init__.py
```

Jika output masih mengarah ke:

```text
/usr/lib/python3/dist-packages/playwright/
```

maka Virtual Environment belum aktif.

---

## ▶️ Menjalankan Program

Pastikan Virtual Environment sudah aktif:

```bash
source venv/bin/activate
```

Kemudian jalankan:

```bash
python cek-domain.py
```

Contoh output:

```text
[1/100] Checking https://google.com
[2/100] Checking https://github.com
[3/100] Checking https://openai.com

===================================
SELESAI
Output : hasil_cek_domain_20260608_143522.xlsx
===================================
```

---
