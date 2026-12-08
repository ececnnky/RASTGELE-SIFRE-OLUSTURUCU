import random
import string

print("===== ŞİFRE OLUŞTURUCU =====")

uzunluk = int(input("Şifre uzunluğunu giriniz: "))

karakterler = string.ascii_letters + string.digits + string.punctuation

sifre = ""

for i in range(uzunluk):
    sifre += random.choice(karakterler)

print("Oluşturulan şifre:", sifre)
