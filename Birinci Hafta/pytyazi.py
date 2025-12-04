metin ='Python, Guido van Rossum tarafından 1991 yılında geliştirilmiş bir programlama dilidir. Python, okunabilirliği ve basit sözdizimi ile öne çıkar. Dilin tasarım felsefesi, kod okunabilirliğini vurgular ve bu da onu yeni başlayanlar için ideal kılar. Python, web geliştirme, veri analizi, yapay zeka, bilimsel hesaplama ve otomasyon gibi birçok alanda kullanılır. Python un geniş kütüphane ekosistemi, geliştiricilere güçlü araçlar sunar. Python topluluğu çok aktiftir ve sürekli olarak dilin gelişimine katkıda bulunur. Python programlama dilini öğrenmek, yazılım dünyasında birçok kapı açar.'
metin = metin.lower()

noktalama = ".,!'?;:-"
for n in noktalama:
    metin =metin.replace(n,"")
    
print(metin)    
    
kelimeler= metin.split()

count={}

for kelime in kelimeler:
    if kelime in count:
        count[kelime]+=1
    else:
        count[kelime]=1
    
en_cok = sorted(count.items(),key=lambda x: x[1],reverse=True)[:3]


print(en_cok)