# listy
owoce = ["jabłko", "banan", "wiśnia", "banan"]

# # print(owoce[1])
# # print(owoce[1:])
# owoce.sort()
# print(owoce)
# owoce[1] = "awokado"
# print(owoce)
# # lista jest zmienialna, dlatego funkcje które uruchamiamy do niczego nie przypisujemy
# owoce.append("gruszka")
# print(owoce)
# owoce.sort()
# print(owoce)

# owoce.append(["a", "b"])  # lista w liście
# owoce.extend(["a", "b"])  # lista "płaska"

owoce = [
    ["jabłko", "banan", "wiśnia", "banan"],
    ["awokado", "gruszka", "banan", "jabłko", "abc"],
]
el = owoce[1][2]  # [w][k] kolumna
print(el)
print(owoce[1])
owoce[1][2] = "kiwi"
print(owoce[1])

len(owoce[1])
print(len(owoce[0]))

tekst_CSV = "03/22/2025 jan KOWalski wypłata PLN: 8359"
moja_lista = tekst_CSV.split()
print(moja_lista)
imie = moja_lista[1]
# imie = imie.capitalize()
nazwisko = moja_lista[2]
# nazwisko = nazwisko.lower().capitalize()
moja_lista.append(imie + " " + nazwisko)
moja_lista.pop(1)
moja_lista.pop(1)
print(moja_lista)
moja_lista[4] = moja_lista[4].title()
print(moja_lista)
print("*" * 60)
# kroki - tuple

owoce = ("jabłko", "banan", "wiśnia", "banan")
print(owoce)
x, y, z, a = owoce
print(y)

# zestawy, zbiory
owoce = {"jabłko", "banan", "wiśnia", "banan"}
print(owoce)


unikalne = list(set(owoce))
print(unikalne)

# słowniki
dict = {
    "brand": "Ford",
    "model": "Mondeo",
    "year": "2018",
    10: "abc",
    (1, 5): "parametry",
    "wlasciwosci": ["skora", "klima"],
}
print(dict)

print(dict["model"])

print(dict["wlasciwosci"][1])
dict["year"] = 2023
dict["kolor"] = "czarny"
print(dict.items())
