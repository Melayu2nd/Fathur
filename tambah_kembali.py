# Menambahkan tombol "Kembali pilih dokumen" pada Brankas Dokumen (index.html).
# Pakai (di folder Fathur):  python tambah_kembali.py
import shutil, sys, os
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
if not os.path.exists(p):
    sys.exit("index.html tidak ditemukan. Jalankan dari folder Fathur.")
raw = open(p, encoding="utf-8", newline="").read()
if 'id="vBack"' in raw:
    sys.exit("Fitur sudah terpasang. Tidak ada yang diubah.")
crlf = "\r\n" in raw
s = raw.replace("\r\n", "\n")

OLD_HTML = '<div id="vOpen" class="hidden"><p id="vExp" class="text-xs mut mb-3"></p><div id="vList" class="flex flex-wrap gap-2 mb-4"></div><div id="vView"></div></div>'
NEW_HTML = ('<div id="vOpen" class="hidden"><p id="vExp" class="text-xs mut mb-3"></p>'
 '<div id="vPick"><p class="text-sm font-bold mb-2">Pilih dokumen yang ingin dibuka</p><div id="vList" class="flex flex-wrap gap-2 mb-4"></div></div>'
 '<div id="vBar" class="hidden"><div class="flex items-center justify-between gap-3 mb-3"><button id="vBack" class="chip">← Kembali pilih dokumen</button><span id="vTitle" class="text-xs mut font-bold"></span></div></div>'
 '<div id="vView"></div></div>')

OLD_OPEN = "function vOpenUI(j){vShow('vOpen');"
NEW_OPEN = "function vOpenUI(j){vShow('vOpen');vMode(false);"

OLD_CLICK = ("vq('vList').onclick=async e=>{const b=e.target.closest('button');if(!b)return;const s=vSess();vq('vView').innerHTML='<p class=\"mut text-sm\">Memuat…</p>';\n"
 " try{await vDraw")
OLD_CLICK_FULL_START = "vq('vList').onclick=async e=>{"
NEW_CLICK = ("const vMode=v=>{vq('vPick').classList.toggle('hidden',v);vq('vBar').classList.toggle('hidden',!v);if(!v)vq('vView').innerHTML=''};\n"
 "vq('vBack').onclick=()=>{vMode(false);vPoll();vq('vOpen').scrollIntoView({behavior:'smooth',block:'start'})};\n"
 "vq('vList').onclick=async e=>{const b=e.target.closest('button');if(!b)return;const s=vSess();vq('vTitle').textContent=b.textContent;vMode(true);vq('vView').innerHTML='<p class=\"mut text-sm\">Memuat…</p>';vq('vBar').scrollIntoView({behavior:'smooth',block:'start'});\n"
 " try{await vDraw")

for name, old in [("HTML", OLD_HTML), ("vOpenUI", OLD_OPEN), ("klik dokumen", OLD_CLICK)]:
    if s.count(old) != 1:
        sys.exit(f"Bagian '{name}' tidak ditemukan persis satu kali (ditemukan {s.count(old)}). "
                 "Brankas mungkin sudah Anda ubah. Kirim file ke Claude untuk disesuaikan.")
s = s.replace(OLD_HTML, NEW_HTML).replace(OLD_OPEN, NEW_OPEN).replace(OLD_CLICK, NEW_CLICK)
if crlf:
    s = s.replace("\n", "\r\n")
shutil.copy(p, p + ".bak")
open(p, "w", encoding="utf-8", newline="").write(s)
print("Berhasil. Cadangan: index.html.bak")
