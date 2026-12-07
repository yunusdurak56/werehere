cumle=input("Bir cumle giriniz: ")
print(cumle)
karakter_toplami=0
for harf in cumle :
    if harf != " " :
        karakter_toplami+=1
print("bosluk_haric_karakter_sayisi: ", karakter_toplami)
kelimeler=cumle.split(" ")
print("kelime sayisi: ", len(kelimeler))
print(set(kelimeler))
en_uzun_kelime=""
for kelime in list(set(kelimeler)) :
    if len(kelime)>len(en_uzun_kelime) :
        en_uzun_kelime = kelime
print("En uzun kelime: ", en_uzun_kelime)

