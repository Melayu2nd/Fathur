# Memasang logo BF pada halaman admin: ikon tab, ikon layar utama, dan logo di judul.
# Pakai (di folder Fathur, folder icons harus sudah ada):  python tambah_logo_admin.py
import shutil, sys, os, json
p = sys.argv[1] if len(sys.argv) > 1 else "admin.html"
if not os.path.exists(p):
    sys.exit("admin.html tidak ditemukan. Jalankan dari folder Fathur.")
if not os.path.exists("icons/icon-192.png"):
    sys.exit("Folder icons/ belum ada di sini. Salin dulu isi ikon-aplikasi.zip ke folder Fathur.")
raw = open(p, encoding="utf-8", newline="").read()
if 'rel="apple-touch-icon"' in raw:
    sys.exit("Logo admin sudah terpasang. Tidak ada yang diubah.")
crlf = "\r\n" in raw
s = raw.replace("\r\n", "\n")

OLD_T = "<title>Admin Brankas</title>"
NEW_T = (OLD_T + '\n<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">\n'
 '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n'
 '<link rel="manifest" href="admin.webmanifest">\n'
 '<meta name="theme-color" content="#0b1d2b">\n'
 '<meta name="apple-mobile-web-app-title" content="Admin BF">')
OLD_H = "<body><h2>🔐 Admin Brankas Dokumen</h2>"
NEW_H = ('<body><div style="display:flex;align-items:center;gap:12px;margin-bottom:6px">'
 '<img src="icons/icon-192.png" alt="Logo BF" width="52" height="52" style="border-radius:12px;border:1px solid #ffffff2a">'
 '<h2 style="margin:0">Admin Brankas Dokumen</h2></div>')
for n, o in [("title", OLD_T), ("judul", OLD_H)]:
    if s.count(o) != 1:
        sys.exit(f"Bagian '{n}' tidak ditemukan persis satu kali (ditemukan {s.count(o)}). File tidak diubah. Kirim hasil ini ke Claude.")
s = s.replace(OLD_T, NEW_T).replace(OLD_H, NEW_H)
if crlf:
    s = s.replace("\n", "\r\n")
shutil.copy(p, p + ".bak")
open(p, "w", encoding="utf-8", newline="").write(s)
json.dump({"name": "Admin Brankas Dokumen", "short_name": "Admin BF", "start_url": "./admin.html", "scope": "./",
 "display": "standalone", "background_color": "#0b1d2b", "theme_color": "#0b1d2b",
 "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
           {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]},
 open("admin.webmanifest", "w", encoding="utf-8"), indent=2)
print("Berhasil. Cadangan: admin.html.bak  |  File baru: admin.webmanifest")
