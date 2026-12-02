from database import buat_tabel, isi_data_awal, tutup_koneksi
from rich.panel import Panel
from utils import bersihkan_layar, tunggu, console
from crud import tambah_pesanan, lihat_pesanan, edit_pesanan, hapus_pesanan
from fitur import cari_nama, filter_status, urutkan_deadline, total_pendapatan


def tampilkan_menu():
    isi = (
        "1. Tambah Pesanan\n"
        "2. Lihat Pesanan\n"
        "3. Edit Pesanan\n"
        "4. Hapus Pesanan\n"
        "5. Cari berdasarkan nama pelanggan\n"
        "6. Filter berdasarkan status\n"
        "7. Urutkan berdasarkan deadline\n"
        "8. Total pendapatan\n"
        "9. Keluar"
    )
    console.print(Panel(isi, title="SISTEM PENCATATAN JOKI TUGAS", expand=False))


def main():
    buat_tabel()
    isi_data_awal()
    while True:
        bersihkan_layar()
        tampilkan_menu()
        pilih = input("Pilih menu (1-9): ")

        if pilih == "1":
            tambah_pesanan()
        elif pilih == "2":
            lihat_pesanan()
        elif pilih == "3":
            edit_pesanan()
        elif pilih == "4":
            hapus_pesanan()
        elif pilih == "5":
            cari_nama()
        elif pilih == "6":
            filter_status()
        elif pilih == "7":
            urutkan_deadline()
        elif pilih == "8":
            total_pendapatan()
        elif pilih == "9":
            print("Terima kasih, program selesai.")
            tutup_koneksi()
            break
        else:
            print("Pilihan tidak valid!")
        tunggu()
        

main()