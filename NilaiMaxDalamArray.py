#menghitung nilai maksimal array
n = int(input("Masukkan jumlah data: "))

A = []
for i in range(n):
    angka = int(input(f"Masukkan elemen ke-{i}: "))
    A.append(angka)

max = A[0]

for i in range(1, n):
    if A[i] > max:
        max = A[i]

print("Nilai maksimum =", max)
