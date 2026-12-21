# Setelah klik "Kembali pilih dokumen": tampilkan SEMUA pilihan dokumen.
# Dokumen yang disetujui bisa diklik, yang belum disetujui tampil abu-abu (terkunci),
# plus tombol "Ajukan akses dokumen lain". Jalankan SETELAH tambah_kembali.py.
# Pakai (di folder Fathur):  python tambah_pilihan.py
import shutil, sys, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
if not os.path.exists(p):
    sys.exit("index.html tidak ditemukan. Jalankan dari folder Fathur.")
raw = open(p, encoding="utf-8", newline="").read()
if 'id="vMore"' in raw:
    sys.exit("Fitur sudah terpasang. Tidak ada yang diubah.")
if 'id="vBack"' not in raw:
    sys.exit("Jalankan dulu: python tambah_kembali.py")
crlf = "\r\n" in raw
s = raw.replace("\r\n", "\n")

R = []
R.append(("HTML",
 '<div id="vList" class="flex flex-wrap gap-2 mb-4"></div></div><div id="vBar"',
 '<div id="vList" class="flex flex-wrap gap-2 mb-3"></div>'
 '<p class="text-xs mut mb-4">Dokumen dengan ikon 🔒 belum disetujui. <button id="vMore" class="underline ac font-bold">Ajukan akses dokumen lain</button></p></div><div id="vBar"'))
R.append(("daftar dokumen",
 "vq('vList').innerHTML=j.docs.map(id=>`<button class=\"chip\" data-id=\"${vEsc(id)}\">${vEsc((vDocs.find(d=>d.id===id)||{}).title||id)}</button>`).join('')}",
 "const all=(Array.isArray(vDocs)&&vDocs.length)?vDocs:j.docs.map(id=>({id,title:id}));\n"
 " vq('vList').innerHTML=all.map(d=>j.docs.includes(d.id)?`<button class=\"chip\" data-id=\"${vEsc(d.id)}\">${vEsc(d.title)}</button>`:`<span class=\"chip\" style=\"opacity:.45;cursor:not-allowed\" title=\"Belum disetujui\">🔒 ${vEsc(d.title)}</span>`).join('')}"))
R.append(("tombol ajukan lain",
 "vq('vBack').onclick=()=>{",
 "vq('vMore').onclick=()=>{if(confirm('Sesi akses saat ini akan ditutup dan Anda mengisi form permintaan baru. Lanjutkan?')){localStorage.removeItem('vsess');clearTimeout(vTimer);vShow('vForm');vq('vMsg').textContent='';vq('vForm').scrollIntoView({behavior:'smooth',block:'start'})}};\n"
 "vq('vBack').onclick=()=>{"))
for name, old, new in R:
    if s.count(old) != 1:
        sys.exit(f"Bagian '{name}' tidak ditemukan persis satu kali (ditemukan {s.count(old)}). "
                 "File tidak diubah. Kirim hasil ini ke Claude.")
for name, old, new in R:
    s = s.replace(old, new)
if crlf:
    s = s.replace("\n", "\r\n")
shutil.copy(p, p + ".bak")
open(p, "w", encoding="utf-8", newline="").write(s)
print("Berhasil. Cadangan: index.html.bak")
