# IMPULS 7: DER FEHLERTOLERANTE MESSDATEN-PARSER
# Ziel: Typische Laufzeitfehler (ValueError, ZeroDivisionError, KeyError) sauber mit try-except behandeln.
# Zeitansatz: ca. 20-30 Minuten
#
# Szenario:
# Ein Messfühler liefert Ping-Zeiten und Antwort-Codes als rohe Textzeilen.
# Manche Zeilen sind fehlerhaft formatiert, enthalten Buchstaben statt Zahlen oder leere Werte.
# Das Skript darf unter keinen Umständen abstürzen!
#
# Aufgabenstellung für Azubis:
# 1. Durchlauft die Rohdaten in einer for-Schleife.
# 2. Versucht mit try-except die Werte zu extrahieren:
#    - Wandelt die Ping-Zeit in float um.
#    - Wenn die Zeile ungültig ist (z. B. "TIMEOUT" statt Zahl) -> ValueError abfangen,
#      Fehlerzeile protokollieren und mit 'continue' zum nächsten Eintrag.
# 3. Sammelt alle gültigen Ping-Zeiten in einer Liste 'valid_pings'.
# 4. Berechnet am Ende den Mittelwert aller gültigen Pings.
#    - Sichert die Berechnung mit ZeroDivisionError ab (falls keine gültigen Werte existieren!).


# --- Vorgegebenes Starter-Kit ---

raw_sensor_data = [
    "12.4",
    "15.8",
    "TIMEOUT",       # Fehler: keine Zahl
    "11.2",
    "N/A",           # Fehler: keine Zahl
    "9.7",
    "120.5",
    "",              # Fehler: leerer String
    "14.1"
]

valid_pings = []
error_count = 0

for line in raw_sensor_data:
    try:
        line = float(line)
        valid_pings.append(line)
    except ValueError as err:
        print(f"ValueError | {err}")
        error_count += 1
        continue

# TODO 2: Durchschnittswert berechnen und mit try-except (ZeroDivisionError) absichern
# try:...

try:
    print(sum(valid_pings) / len(valid_pings))
except ZeroDivisionError as err:
    print(f"ZeroDivisionError | {err}")
    error_count += 1