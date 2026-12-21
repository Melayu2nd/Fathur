# Menambahkan tag ikon ke index.html (aman dijalankan berulang kali).
# Pakai:  python tambah_ikon.py
import os, shutil, sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
if not os.path.exists(p):
    sys.exit("index.html tidak ditemukan di folder ini. Jalankan script dari folder Fathur.")
s = open(p, encoding="utf-8").read()
if 'rel="manifest"' in s:
    sys.exit("Sudah terpasang sebelumnya. Tidak ada yang diubah.")
if s.count("</head>") != 1:
    sys.exit("Tag </head> tidak ditemukan atau ada lebih dari satu. Pasang manual dari file snippet-head.html.")
tags = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "snippet-head.html"), encoding="utf-8").read()
shutil.copy(p, p + ".bak")
open(p, "w", encoding="utf-8").write(s.replace("</head>", tags + "\n</head>"))
print("Berhasil. Cadangan: index.html.bak")
