#python triangle
n = int(input("Masukkan jumlah baris: ")) #masukkan nilai n = 5
for i in range (1, n+1):
# => jika idak dimulai dari 1 maka indexnya 0 dan tidak akan ada yang dicetak
    for j in range (i):
        print("*", end="")
    print()