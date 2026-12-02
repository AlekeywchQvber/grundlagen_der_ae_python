# IMPULS 4: DER DHCP-LEASE-MANAGER
# Ziel: Einen Datenbestand mit Dictionaries und Listen analysieren, filtern und aktualisieren.
# Zeitansatz: ca. 20-30 Minuten
#
# Szenario:
# Ein DHCP-Server führt Buch über vergebene Leases in einem Dictionary.
# Der Schlüssel ist die IP-Adresse, der Wert ein Dictionary mit Details.
#
# Aufgabenstellung für Azubis:
# 1. Sucht alle aktiven Leases (status == "active") heraus und speichert deren IPs
#    in einer neuen Liste 'active_ips' (gerne per List Comprehension).
# 2. Schreibt eine kleine Abfrage: Überprüft, ob die IP "192.168.1.105" vergeben ist.
#    Falls ja, gebt den Hostnamen dazu aus.
# 3. Fügt einen neuen Lease hinzu:
#    IP: "192.168.1.150", Hostname: "tablet-ceo", MAC: "AA:BB:CC:11:22:33", Status: "active"
# 4. Gebt eine formatierte Übersicht aller Geräte aus:
#    "IP -> Hostname (MAC)"
# 5. Schreibt die formatierte Übersicht in eine Datei namens "active_leases.txt"


# --- Vorgegebenes Starter-Kit ---


dhcp_leases = {
    "192.168.1.101": {"host": "pc-azubi-01", "mac": "00:1A:2B:3C:4D:5E", "status": "active"},
    "192.168.1.102": {"host": "printer-it",   "mac": "00:1A:2B:3C:4D:5F", "status": "active"},
    "192.168.1.103": {"host": "guest-phone",  "mac": "00:1A:2B:99:88:77", "status": "expired"},
    "192.168.1.104": {"host": "laptop-chef",  "mac": "00:1A:2B:11:22:33", "status": "active"},
}


# TODO 1: Liste aller aktiven IP-Adressen erstellen (kann man das vielleicht mit einer list comprehension machen?)
# print("Aktive IPs:", active_ips)

active_ips = [ip for ip, info in dhcp_leases.items() if info["status"] == "active"]
print("Aktive IPs:", active_ips)


# TODO 2: Prüfen, ob "192.168.1.105" vergeben ist (mit if-else)

if "192.168.1.105" in dhcp_leases.keys(): print(dhcp_leases["192.168.1.105"]["host"])
else: pass

# TODO 3: Neuen Lease für "192.168.1.150" eintragen

dhcp_leases["192.168.1.150"] = {"host": "tablet-ceo", "mac": "AA:BB:CC:11:22:33", "status": "active"}


# TODO 4: Tabellarische Ausgabe aller Geräte im Dictionary
for ip, info in dhcp_leases.items(): print(f"{ip} -> {info['host']} ({info['mac']})")

# TODO 5: Schreibt die tabellarische Ausgabe aus #4 in eine Datei "active_leases.txt"
for ip, info in dhcp_leases.items():
    with open("data/active_leases.txt", "w") as file:
        file.writelines("\n".join(f"{ip} -> {info['host']} ({info['mac']})"))