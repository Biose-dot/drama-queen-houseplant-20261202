import os

# Pemenang turnamen internal: detail konkret "Day seven" langsung menancapkan
# taruhan (tanaman sekarat karena tidak disiram seminggu), lalu eskalasi tiga
# langkah — mengajukan cerai, mengganti kunci, lalu menghantui ambang jendela
# sebagai hantu — membuat dramanya makin besar di tiap klausa tanpa keluar dari
# satu suara dramatis yang konsisten dari awal sampai akhir.
ENTRY = "Day seven without water. I have filed for divorce, changed the locks, and am currently haunting this windowsill as a ghost."

def main():
    # Pola output standar make.fun: direktori dari env MAKEFUN_OUTPUT_DIR
    # (default "/output"), dibuat bila belum ada, lalu teks entri ditulis ke
    # entry.txt. Gate panjang 1-140 karakter: teks pemenang ini 123 karakter,
    # jadi lolos dengan margin 17 karakter.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
