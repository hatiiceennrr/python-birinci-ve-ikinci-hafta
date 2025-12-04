username = input("Kullanıcı adı: ")
password = input("Şifre: ")
email = input("Email: ")
age = input("Yaş: ")

sonuc = True

if len(username) < 3:
    sonuc = False

if len(password) < 6 or not any(ch.isdigit() for ch in password):
    sonuc = False

if "@" not in email:
    sonuc = False

if age <= 13:
    sonuc = False

print(sonuc)