print("Czesc. 123")
import cowsay

# cowsay.cow("Cześć")
# cowsay.turkey("Cześć")
# print(cowsay.char_names)
# CTRL / - comment/uncomment

"""
Wielo-

linijowy

komentarz
"""
print("tekst", "inny tekst")
print("tekst" + "inny tekst")  # konkatenacja tekstów &
print("*" * 60)

# zmienne
x = 5
y = 10
z = x + y
print(z)
x = "Ala ma kota"
print(x)
abc = None

źdźbło = 123

print(źdźbło)

x, y, z = 2, "Ala", 5  # testowanie deklaracji kilku zmiennych

x = "Ala ma kota"  # str
y = 12  # int
z = 12.43  # float
q = 0.3  # 30% - procentów nie dajemy
w = True
y = "10.44"
xx = float(y) + z
print(xx)
wynik = round(xx, 2)  # zaokrąglamy do dwóch miejsc po przecinku
print(wynik)

wakacje = "Łeba"
kiedy = 15
kasa = 1234.12545678
print("Na wakacje pojadę", kiedy, "do miasta", wakacje)
# alternatywa - F - string
print(f"Na wakacje pojadę: {kiedy} do miasta: {wakacje} wydam: {kasa:,.2f}")
ładna_liczba = f"{kasa:,.2f}".replace(",", " ")
print(f"Liczba::{ładna_liczba}")
print(len(ładna_liczba))
print(type(ładna_liczba))
print("tekst", "inny", "tekst", sep="-")  # zmiana separatora
b = "Hello, World!"
print(b[2:5])

imie = "seweryn"
# Stringi są niezmienne, dlatego trzeba przygotowywać kopię obiektu
poprawione_imie = imie.upper()
print(poprawione_imie)

# imie = imie.title()
# imie = imie.replace("n", "ń")
# Łańcuch wywołań
imie = imie.title().replace("n", "ń")
print(imie)

tekst_CSV = "03/22/2025 jan KOWalski wypłata PLN: 8359"
print("Rok:", tekst_CSV[6:10])
print("Miesiąc:", tekst_CSV[0:2])
print("Dzień:", tekst_CSV[3:5])
koniec = tekst_CSV.find("wypłata")

imienazwisko = tekst_CSV[11:koniec]
imienazwisko = imienazwisko.lower().capitalize()
spacja = imienazwisko.find(" ")
imie = imienazwisko[0:spacja]
nazwisko = imienazwisko[(spacja + 1) :]
nazwisko = nazwisko.capitalize()
print("Imię i nazwisko:", imie, nazwisko)
wyplata = tekst_CSV.find(":")
wartosc = tekst_CSV[(wyplata + 1) :]
print("Wypłata:", wartosc)
euro = float(wartosc) / 4.33
print(f"Wypłata w euro: {euro:.2f}")


# spacja=tekst_CSV.find(" ")
# imie = tekst_CSV[11:]
# print(imie)

from datetime import datetime, date, timedelta

# Pobranie aktualnego czasu
teraz = datetime.now()
print(f"Teraz jest: {teraz}")
print(f"Teraz jest: ", teraz)

# Tworzenie daty
urodziny = date(1995, 10, 25)
print(f"Urodziny: {urodziny}")

# Arytmetyka dat
# Co będzie za 100 dni
przyszłość = teraz + timedelta(days=100)
print(f"Za 100 dni będzie: {przyszłość.date()}")

# Zmiana formatu
ladna_data = teraz.strftime("%d/%m/%Y")
print(ladna_data)
# CTRL + SPACJA - podpowiedzi
data_prawidłowa = datetime.strptime(tekst_CSV[0:10], "%m/%d/%Y").date()
print(data_prawidłowa)
