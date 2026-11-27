# CHALLENGE 2: DIE TICKET-WARTESCHLANGE
# Ziel: Verwaltung einer Helpdesk-Warteschlange mit grundlegenden Listen-Operationen.
#
# Anforderungen:
# 1. Erstellt eine Liste "tickets" mit drei Supportfällen:
#    "Drucker streikt", "Passwort vergessen", "WLAN langsam".
# 2. Fügt am Ende der Liste ein neues Ticket hinzu: "VPN verbindet nicht".
# 3. NOTFALL! Das Ticket "Serverraum überhitzt" muss sofort an die ALLERERSTE Stelle
#    der Warteschlange gesetzt werden.
# 4. Das erste Ticket wird nun bearbeitet und aus der Liste entfernt.
#    Speichert das bearbeitete Ticket in einer Variablen und gebt es aus.
# 5. Ein Nutzer gibt Entwarnung: Entfernt das Ticket "WLAN langsam" gezielt
#    anhand seines Textes aus der Liste.
# 6. Gebt die aktuelle Anzahl der offenen Tickets mit len() aus.
# 7. Gebt die nächsten ZWEI Tickets als Vorschau (Teilliste/Slice) aus, sowie
#    das Ticket, das als Letztes eingegangen ist.
# 8. Prüft (als True/False-Ausgabe), ob "Passwort vergessen" noch in der Liste steht.


# --- Ab hier startet euer Code ---

tickets = ["Drucker streikt", "Passwort vergessen", "WLAN langsam"]

tickets.append("VPN verbindet nicht")

tickets.insert(0,"Serverraum überhitzt")

ticket = tickets.pop(0)

print(ticket)

tickets.remove("WLAN langsam")

print(f"Anzahl Tickets: {len(tickets)}")

print(tickets[0:2] + [tickets[-1]])

print("Passwort vergessen" in tickets)