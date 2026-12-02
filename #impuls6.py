# IMPULS 6: DER BENUTZERKONTEN-PROVISIONER
# Ziel: Mitarbeiternamen einlesen, standardisierte Benutzernamen und Kennwörter generieren.
# Zeitansatz: ca. 20-30 Minuten
#
# Aufgabenstellung für Azubis:
# 1. Importiert 'random', 'string' und 'csv'.
# 2. Schreibt eine Hilfsfunktion generate_password(length=10), die zufällige Ziffern
#    und Buchstaben kombiniert.
# 3. Schreibt eine Hilfsfunktion make_username(firstname, lastname):
#    - Wandelt Vorname und Nachname in Kleinbuchstaben um.
#    - Erzeugt das Schema: erster Buchstabe des Vornamens + '.' + Nachname (z. B. "m.mustermann").
# 4. Verarbeitet die gegebene Roh-Mitarbeiterliste:
#    - Erzeugt für jeden Mitarbeiter Username und Passwort.
#    - Gebt das Ergebnis als formatierte Tabelle auf der Konsole aus.


# --- Vorgegebenes Starter-Kit ---


import random
import string
import csv

with open("data/names.txt", "r", encoding="utf-8") as file:
    raw_employees = file.readlines()

def make_username(firstname, lastname):
    # TODO 1: Erstellt z.B. "f.bauer" aus "Felix" und "Bauer"
    username = f"{firstname[0].lower()}.{lastname.lower()}"
    return username

def generate_password(length=10):
    # TODO 2: Zufälliges Passwort aus Buchstaben und Zahlen generieren
    meow = string.ascii_letters + string.digits
    password = "".join(random.choices(meow, k=length))
    return password

print(f"{'NAME':<25} | {'BENUTZERNAME':<15} | {'INITIALPASSWORT'}")
print("-" * 60)

# TODO 3: Durchlauft raw_employees, wendet die Funktionen an und gebt die Tabelle aus
for e in raw_employees:
    e=e.split()
    full_name = f"{e[0]} {e[1]}"
    print(f"{full_name:<25} | {make_username(e[0], e[1]):<15} | {generate_password()}")