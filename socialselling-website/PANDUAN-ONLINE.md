# Panduan Online: socialselling.id

Folder `socialselling-website` berisi website lengkap: Home, Konsultasi, Terima Kasih, dan halaman 404.

## 1. Upload ke Netlify (±5 menit)
Disarankan paket **Personal (US$9/bulan, 1.000 kredit)**. Paket Free cukup untuk mencoba, tetapi website dihentikan sementara bila kredit bulanan habis.

1. Daftar atau login di https://app.netlify.com (bisa memakai akun Google heri.ardin@socialselling.id).
2. Buka https://app.netlify.com/drop.
3. Seret folder **socialselling-website**, foldernya dan bukan file zip, ke kotak upload. Website langsung online di alamat sementara seperti `nama-acak.netlify.app`.
4. Ganti nama situs di Project configuration → Change project name, misalnya `socialselling`. Alamat sementaranya menjadi `socialselling.netlify.app`.

## 2. Aktifkan form konsultasi
1. Di dashboard situs, buka menu **Forms** → **Enable form detection**.
2. Upload ulang folder yang sama: buka **Deploys**, lalu seret folder ke area drag & drop di bagian bawah halaman. Form baru terdeteksi setelah upload ulang ini.
3. Di **Forms** → **Form notifications**, tambahkan Email notification ke heri.ardin@socialselling.id agar setiap lead langsung masuk ke email.

## 3. Hubungkan domain dari Namecheap
**Di Netlify:**
1. Buka **Domain management** → **Add a domain**.
2. Ketik `socialselling.id`, lalu pilih untuk tetap memakai DNS di Namecheap (external DNS).

**Di Namecheap:**
1. Buka Domain List → socialselling.id → **Manage** → **Advanced DNS**.
2. **Hapus** record lama yang mengarah ke Notion atau parking page, yaitu A, CNAME `www`, atau URL Redirect.
3. **Jangan hapus** record MX dan TXT, karena keduanya untuk email @socialselling.id.
4. Tambahkan dua record berikut:

| Type | Host | Value |
|---|---|---|
| ALIAS Record | @ | apex-loadbalancer.netlify.com |
| CNAME Record | www | socialselling.netlify.app *(nama situs Anda di Netlify)* |

   Jika tipe ALIAS tidak tersedia, pakai **A Record**, host `@`, value `75.2.60.5`.

5. Tunggu 15 menit sampai 24 jam. Netlify akan memasang HTTPS (gembok) secara otomatis.
6. Di Netlify **Domain management**, pastikan **socialselling.id** (tanpa www) menjadi **Primary domain**. Dengan begitu www.socialselling.id dan alamat .netlify.app otomatis dialihkan ke socialselling.id.
7. Setelah website baru aktif, langganan Super.so untuk situs Notion lama boleh dihentikan.

**Catatan:** file `_redirects` sudah berisi pengalihan dari URL lama Notion (misalnya /konsultasi-gratis, /contact, /branding-marketing) ke halaman baru, dan dari socialselling.netlify.app ke socialselling.id. Jika nama situs Netlify Anda bukan "socialselling", ubah nama itu di dalam file `_redirects`.

## 4. Pasang kalender booking Google
1. Buka Google Calendar (heri.ardin@socialselling.id) → **Create** → **Appointment schedule**.
2. Atur durasi 30 menit, jam kerja, dan Google Meet, lalu **Save**.
3. Klik **Share** → salin **Booking page link**.
4. Buka file `socialselling-website/assets/js/main.js` dengan Notepad atau TextEdit, lalu tempel link tersebut di baris:
   `var BOOKING_URL = "";` → `var BOOKING_URL = "https://calendar.app.google/....";`
5. Simpan, lalu upload ulang folder ke Netlify (Deploys → drag & drop).

Selama link belum dipasang, tombol "Pilih jadwal" membuka WhatsApp 0812-1010-4519.

## 5. Setelah online
- Daftarkan situs di **Google Search Console** (pilih tipe *Domain*, verifikasi lewat TXT record di Namecheap), lalu kirim `https://socialselling.id/sitemap.xml`.
- Di Search Console, pakai **URL Inspection → Request indexing** untuk halaman utama dan /konsultasi/.
- Buat **Google Business Profile** dengan alamat Ruko Urbana dan link ke socialselling.id.
- Pasang kode Google Analytics 4 atau Meta Pixel di `terima-kasih/index.html` (sudah ada penanda tempatnya) untuk menghitung konversi.
- Setiap kali ada perubahan, cukup upload ulang folder di Netlify → Deploys.

## 6. Menambah artikel Playbook
Cover artikel dibuat dengan `tools/make_cover.py`:
`python3 tools/make_cover.py "Judul artikel" "Kategori" socialselling-website/assets/img/covers/slug-artikel.jpg`

Artikel ada di folder `playbook/`, satu folder untuk setiap artikel. Cara termudah: kirim draf artikel Anda ke Claude, lalu Claude membuatkan folder artikel baru dan memperbarui `playbook/index.html` serta `sitemap.xml`. Setelah itu upload ulang foldernya ke Netlify.
