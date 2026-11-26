cars = ["audi", "bwm", "skoda", "kia"]

for pojazd in cars:
    print(f"Samochód: {pojazd}")
    if pojazd == "skoda":
        print("Kupię")
    else:
        print("Nie kupię")
# alternatywa
for nr in range(len(cars)):
    if cars[nr] == "skoda":
        print(f"Samochód: {cars[nr]} - kupię")
    else:
        print(f"Samochód: {cars[nr]} - nie kupię")

garaz = {"Toyota": "Corolla", "Mazda": "CX-5", "BMW": "M3", "Tesla": "Model S"}

for marka, model in garaz.items():
    print(f"Marka: {marka} | Model: {model}")

# auta_szczegoly = {
#     "WA12345": {"marka": "Toyota", "rok": 2020, "przebieg": 50000},
#     "KR67890": {"marka": "BMW", "rok": 2018, "przebieg": 120000},
# }
# alternatywa - import

from slownik import auta_szczegoly as kolekcja

for rejestracja, dane in kolekcja.items():
    print(f"Rejestracja: {rejestracja} | Przebieg: {dane["przebieg"]}")

from slownik import garaz

from prettytable import PrettyTable as pt

tabelka = pt(["Pojazd", "Rocznik"])

for marka, dane in garaz.items():
    # print(f"Marka: {marka} | Rocznik: {dane[1][0]}")
    tabelka.add_row([marka, dane[1][0]])

print(tabelka)
csv = tabelka.get_csv_string()
print(csv)
