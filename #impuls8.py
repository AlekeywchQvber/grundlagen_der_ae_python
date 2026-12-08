# IMPULS 8: DER DYNAMISCHE PIZZA-KONFIGURATOR
# Ziel: Die Funktionsmechanismen von *args (Beläge) und **kwargs (Sonderwünsche) praktisch anwenden.
# Zeitansatz: ca. 20-30 Minuten
#
# Szenario:
# Ihr entwickelt das Kassensystem für eine Pizzeria. Damit Bestellungen flexibel 
# aufgenommen werden können, braucht ihr eine Funktion, die aus beliebig vielen 
# Zutaten und optionalen Sonderwünschen einen lesbaren Bestelltext für die Küche baut.
#
# Beispiel-Aufruf:
# bestellung_erstellen("Margherita", "Salami", "Pilze", "Extra Käse", groesse="Groß", rand="Käse")
# Ergibt:
# "Pizza Margherita mit Salami, Pilze, Extra Käse (Sonderwünsche: groesse: Groß, rand: Käse)."
#
# Aufgabenstellung für Azubis:
# 1. Schaut euch den Funktionskopf bestellung_erstellen(basis, *belaege, **sonderwuensche) an.
# 2. Wenn keine zusätzlichen *belaege angegeben wurden:
#    Lautet der erste Teil einfach "Pizza <basis> ohne Extrabelag".
#    Andernfalls hängt die Beläge mit Komma getrennt an: "Pizza <basis> mit <belag1>, <belag2>".
# 3. Prüft, ob **sonderwuensche übergeben wurden.
#    Falls ja: Formatiert jedes Key-Value-Paar als "key: value", trennt mehrere mit ", " 
#    und hängt das Ganze in Klammern an: " (Sonderwünsche: ...)".
# 4. Wenn keine Sonderwünsche übergeben wurden, entfällt der Klammer-Teil komplett.
# 5. Beendet den gesamten Satz mit einem Punkt und gebt den fertigen String zurück.


# --- Vorgegebenes Starter-Kit ---


def bestellung_erstellen(basis, *belaege, **sonderwuensche):
    # TODO 1: Prüft, ob *belaege vorhanden sind und baut den Basissatz zusammen
    if belaege:
        bestelltext = f"Pizza {basis} mit " + ", ".join(belaege)
    else:
        bestelltext = f"Pizza {basis} ohne Extrabelag"

    # TODO 2: Prüft, ob **sonderwuensche vorhanden sind, formatiert sie und hängt sie an
    if sonderwuensche:
        wuensche_text = ", ".join(f"{k}: {v}" for k, v in sonderwuensche.items())
        bestelltext = bestelltext + f" (Sonderwünsche: {wuensche_text})"

    # TODO 3: Punkt ans Ende setzen und den fertigen String zurückgeben
    return bestelltext + "."

print(bestellung_erstellen("Margherita"))
# Erwartet: Pizza Margherita ohne Extrabelag.


print(bestellung_erstellen("Funghi", "Schinken", "Oliven", scharf="Ja"))
# Erwartet: Pizza Funghi mit Schinken, Oliven (Sonderwünsche: scharf: Ja).


print(bestellung_erstellen("Salami", "Zwiebeln", "Peperoni", "Mais", teig="Vollkorn", geschnitten="Ja"))
# Erwartet: Pizza Salami mit Zwiebeln, Peperoni, Mais (Sonderwünsche: teig: Vollkorn, geschnitten: Ja).