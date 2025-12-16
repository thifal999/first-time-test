import praktikum1_pelanggan
import praktikum1_barang

global notrans,tgltrans,kdbrg,nmbrg,harga,jumlah
def input_transaksi():
    print("\nData Transaksi Penjualan")
    print("----------------------------------------")
    print("Nomor transaksi:",notrans)
    print("Tanggal transaksi:",tgltrans)
    praktikum1_pelanggan.input_pelanggan()

    praktikum1_barang.input_barang()
    harga=int(praktikum1_barang.harga)
    print("Jumlah pesan:",jumlah)
    totalhrg=harga*jumlah
    print("Total harga:",totalhrg)

notrans=input("Masukkan nomor transaksi:")
tgltrans=input("Masukkan tanggal transaksi:")
jumlah=int(input("Masukkan jumlah pesan:"))
