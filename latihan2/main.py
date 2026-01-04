from utils import total_harga, parse_list

data_input = input("Masukkan data harga (pisahkan dengan spasi): ")
data = parse_list(data_input)

total = total_harga(data)
print("Total harga barang:", total)