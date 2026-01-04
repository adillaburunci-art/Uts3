from utils import total_harga, parse_list

jumlah_pelanggan = int(input("Masukkan jumlah pelanggan: "))

total_semua_barang = 0
total_semua_harga = 0

for i in range(1, jumlah_pelanggan + 1):
    print(f"\nPelanggan ke-{i}")
    data_input = input(
        "Masukkan harga barang (pisahkan dengan spasi): "
    )

    data = parse_list(data_input)
    total = total_harga(data)

    print("Total harga pelanggan:", total)

    total_semua_barang += len(data)
    total_semua_harga += total

print("\n===== RINGKASAN =====")
print("Jumlah pelanggan     :", jumlah_pelanggan)
print("Total barang dibeli  :", total_semua_barang)
print("Total seluruh harga  :", total_semua_harga)