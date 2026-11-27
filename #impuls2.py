# IMPULS 2: DER FIREWALL-PAKETFILTER (Level Up)
# Ziel: Eingehende Netzwerk-Pakete anhand eines priorisierten Regelwerks prüfen und filtern.
# Zeitansatz: ca. 25-30 Minuten
#
# Szenario:
# Ihr betreibt einen Linux-Server. Eure Firewall arbeitet nach dem "First-Match"-Prinzip:
# Die erste zutreffende Regel von oben nach unten entscheidet über das Paket.
#
# Regelwerk der Firewall (Reihenfolge beachten!):
# 0. BLACKLIST: Alle Pakete von IPs aus der 'blocked_ips'-Liste -> sofort "DROP" (höchste Priorität!)
# 1. SSH: Port 22 mit Protokoll "TCP" darf NUR von der Admin-IP "10.0.0.99" erreicht werden -> "ACCEPT"
# 2. WEB: Port 80 und Port 443 mit Protokoll "TCP" sind für ALLE erlaubten IPs offen -> "ACCEPT"
# 3. DNS: Port 53 mit Protokoll "UDP" ist erlaubt -> "ACCEPT"
# 4. DEFAULT-DENY: Alle anderen Pakete werden blockiert -> "DROP"
#
# Aufgabenstellung für Azubis:
# 1. Vervollständigt die if-elif-else Logik in der for-Schleife (inkl. Blacklist & Protokoll-Check).
# 2. Zählt akzeptierte und verworfene Pakete und gebt jedes Paket sauber formatiert aus.
# 3. Berechnet am Ende die Drop-Rate in Prozent. Liegt diese über 40%, gebt eine
#    Warnung ("ACHTUNG: Möglicher Portscan / Angriff erkannt!") aus.


# --- Vorgegebenes Starter-Kit ---


blocked_ips = ["185.220.101.5", "91.240.118.172"]
ADMIN_IP = "10.0.0.99"


incoming_packets = [
    {"src": "192.168.1.50",   "port": 80,  "proto": "TCP"}, # Sollte ACCEPT sein
    {"src": "10.0.0.99",      "port": 22,  "proto": "TCP"}, # Sollte ACCEPT sein (Admin)
    {"src": "185.220.101.5",  "port": 80,  "proto": "TCP"}, # Falle: Port 80, aber auf Blacklist! -> DROP
    {"src": "192.168.1.20",   "port": 53,  "proto": "UDP"}, # Sollte ACCEPT sein (DNS)
    {"src": "192.168.1.25",   "port": 53,  "proto": "TCP"}, # Falle: Port 53, aber falsches Protokoll! -> DROP
    {"src": "45.33.32.156",   "port": 445, "proto": "TCP"}, # Sollte DROP sein (SMB)
    {"src": "192.168.1.60",   "port": 443, "proto": "TCP"}, # Sollte ACCEPT sein
    {"src": "203.0.113.42",   "port": 22,  "proto": "TCP"}, # Sollte DROP sein (Fremde IP auf SSH)
    # {"src": "203.0.113.42",   "port": 22,  "proto": "TCP"},
    # {"src": "203.0.113.42",   "port": 22,  "proto": "TCP"},
    # {"src": "203.0.113.42",   "port": 22,  "proto": "TCP"},
    # {"src": "203.0.113.42",   "port": 22,  "proto": "TCP"},
    # {"src": "203.0.113.42",   "port": 22,  "proto": "TCP"},
    # {"src": "203.0.113.42",   "port": 22,  "proto": "TCP"},
]


accepted_count = 0
dropped_count = 0


print("Firewall Monitoring aktiv...\n")


for pkt in incoming_packets:
    src = pkt["src"]
    port = pkt["port"]
    proto = pkt["proto"]
    action = ""
    reason = ""

    # TODO 0: Prüft zuerst, ob 'src' in der Blacklist (blocked_ips) steht
    # if ...:
    #     action = "DROP"
    #     reason = "Blacklist"
    if src in blocked_ips:
        action = "DROP"
        reason = "Blacklist"
    # TODO 1: Überprüft Regel 1 (SSH über TCP nur für ADMIN_IP)
    # elif ...:
    elif port == 22 and proto == "TCP" and src == ADMIN_IP:
        action = "ACCEPT"
        reason = "Admin"
    # TODO 2: Überprüft Regel 2 (Webserver-Ports 80 oder 443 über TCP)
    # elif ...:
    elif (port == 80 or port == 443) and proto == "TCP":
        action = "ACCEPT"
        reason = "Web"
    # TODO 3: Überprüft Regel 3 (DNS über UDP)
    # elif ...:
    elif port == 53 and proto == "UDP":
        action = "ACCEPT"
        reason = "DNS"
    # TODO 4: Default-Regel (Alles andere droppen)
    # else:
    else:
        action = "DROP"
        reason = "Default-Deny"
    # TODO 5: Zähler aktualisieren und Zeile ausgeben
    # Beispiel-Ausgabe: [DROP] 185.220.101.5 -> Port 80/TCP (Grund: Blacklist)
    accepted_count += 1 * (action == "ACCEPT")
    dropped_count += 1 * (action == "DROP")
    print(f"[{action}] {src} -> Port {port}/{proto} (Grund: {reason})")
    pass


# TODO 6: Abschluss-Statistik ausgeben (inkl. Prozentberechnung & Alarm bei > 40% Drops)
prozent = (dropped_count - accepted_count) / dropped_count * 100

print("╔═══════════STATISTIK════════════╗")
print(f"╠ Akzeptiert: {accepted_count}")
print(f"╠ Abgelehnt: {dropped_count}")
print(f"╠ Prozent: {prozent} %")

if (prozent >= 50):
    print(f"╠ ⚠️⚠️⚠️ DROP-SATZ ÜBER 50% ⚠️⚠️⚠️")
    print("╚════════════════════════════════╝")
    print("ACHTUNG: Möglicher Portscan / Angriff erkannt!")
else:
    print("╚════════════════════════════════╝")
