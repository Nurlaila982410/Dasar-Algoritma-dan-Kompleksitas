#List Bilangan Prima
n = int(input("Masukkan batas bilangan: "))

for num in range(2, n+1):
    angka = 0

    for i in range(1, num+1):
        if num % i == 0:
            angka += 1

    if angka == 2:
        print(num)