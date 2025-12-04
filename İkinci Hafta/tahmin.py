import random

sayi = random.randint(1, 100)
hak = 10

print("1 ile 100 arasında bir sayi tuttum. 10 tahmin hakkin var.")

for i in range(0,10):
    tahmin = int(input("Tahmininiz: "))

    if tahmin == sayi:
        print("Tebrikler! Doğru tahmin ettiniz!")
        break
    elif tahmin < sayi:
        print("Daha büyük bir sayi soyleyin.")
    else:
        print("Daha küçük bir sayi soyleyin.")

    hak -= 1
    print("Kalan hak:", hak)

if hak == 0 and tahmin != sayi:
    print("Hakkiniz bitti! Doğru sayi:", sayi)
