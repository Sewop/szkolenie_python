# bloki warunkowe
kolor = "zielony"
if kolor == "biały":
    print("kupię")
elif kolor == "różowy":
    print("SUPER!")
else:
    print("ukradnę")
print("test")

kolor = "biały"
cena = 60000
# kupię w cenie do 65k, zielony

if (kolor == "zielony" or kolor == "biały") and cena <= 65000:
    print("kupię")
else:
    print("nie kupię")
