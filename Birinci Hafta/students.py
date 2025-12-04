students=[]

name = "Ayşe"
surname = "Karaca"
vize = 80
final = 60
ortalama1 = vize*0.4 + final*0.6
if ortalama1 >= 40: 
    sonuc = "Geçti"
else:
    sonuc = "Kaldı"

student1={
    "Ad": name,
    "Soyad": surname,
    "Vize": vize,
    "Final": final,
    "Ortalama": ortalama1,
    "Sonuç": sonuc
}

students.append(student1)

name = "Elif"
surname = "Öztürk"
vize = 40
final = 15
ortalama2 = vize*0.4 + final*0.6
if ortalama2 >= 40:
    sonuc = "Geçti"
else:
    sonuc = "Kaldı"

student2= {
    "Ad": name,
    "Soyad": surname,
    "Vize": vize,
    "Final": final,
    "Ortalama": ortalama2,
    "Sonuç": sonuc
}        

students.append(student2)

name = "Arif"
surname = "Görgülü"
vize = 50
final = 88
ortalama3 = vize*0.4 + final*0.6
if ortalama3 >= 40:
    sonuc = "Geçti"
else:
    sonuc = "Kaldı"

student3={
    "Ad": name,
    "Soyad":surname,
    "Vize": vize,
    "Final": final,
    "Ortalama": ortalama3,
    "Sonuç": sonuc
}        

students.append(student3)

print(students[0])
print(students[1])
print(students[2])