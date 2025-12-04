sicakliklar = [22.5, 23.1, 21.8, 19.5, 18.9, 20.2, 22.7, 24.3, 25.6, 26.2, 25.8, 24.9, 23.7, 22.4, 21.1, 20.8, 19.9, 18.7, 19.2, 20.5, 21.9, 23.3, 22.8, 21.5]

konfor_disi=[]
for i in range(len(sicakliklar)):
    if sicakliklar[i]<20 or sicakliklar[i]>24:
        konfor_disi.append(i)

klima =0
isitici = 0        

for k in sicakliklar:
    if k<18:
        isitici +=1
    if k>25:
        klima +=1

yuksek= max(sicakliklar)
dusuk= min(sicakliklar)
fark=yuksek-dusuk   

toplam=0
for n in sicakliklar:
    toplam += n
ortalama = toplam / len(sicakliklar)    


print("Konfor dışı saatler: ",konfor_disi)
print("Klima çalıştığı saat sayısı: ",klima)
print("Isıtıcı çalıştığı saat sayısı: ",isitici)
print("Gün içindeki sıcaklık farkı: ",fark)
print("Ortalama sıcaklık: ",ortalama)