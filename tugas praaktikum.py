n = int(input("Masukkan jumlah elemen: "))

data = []
for i in range(n):
    item = input(f"Masukkan elemen ke-{i+1}: ")
    data.append(item)

print("\nList awal:", data)

hapus = input("Masukkan elemen yang ingin dihapus: ")

if hapus in data: 
    data.remove(hapus)
    print("\nElemen berhasil dihapus.")

print("List setelah dihapus:", data)