age = int(input("Kullanıcının yaşı: "))
gelir = int(input("Kullanıcın geliri: "))

if age < 18:
    print("Yaşınız kredi için uygun değil. ")
elif (18 <= age < 65) and gelir > 5000:
    print("Kredi onaylandı. ")
elif (18 <= age < 65) and gelir < 5000:
    print("Geliriniz yetersiz. ")
elif 65<= age:
    print("Yaşınız kredi için uygun değil." )