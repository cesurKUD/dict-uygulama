meme_dict = {
    "CREEPY":"Korkunç",
    "ROFL":"Bir şakaya verilen cevap",
    "AGGRO":"agresifleşmek/sinirlenmek",
    "LOL":"Komik bir şeye verilken cevap"
}
word = input("Anlamadığınız kelime nedir?(HARFLERİ BÜYÜK YAZ)")

if word in meme_dict.keys():
    print("Anlamı: "+meme_dict[word])
else:
    print("Sözlükte bu kelime yok")
