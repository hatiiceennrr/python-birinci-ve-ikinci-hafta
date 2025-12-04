toplam = 0

for i in range(10):
    sayi = int(input("Bir sayı girin: "))

    if sayi % 2 == 0:   
        continue

   
    toplam += sayi
    print("Tek sayı eklendi:", sayi)

print("Tek sayıların toplamı:", toplam)
