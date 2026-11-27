# IMPULS 1: DER SUBNETZ-HOST-RECHNER
# Ziel: Berechnet für eine gegebene CIDR-Präfixlänge (/24, /26, /28) die Anzahl möglicher Hosts.
# Zeitansatz: ca. 20-30 Minuten
#
# Hintergrund:
# In IPv4 besteht eine Adresse aus 32 Bits. Bei einem Präfix von /24 sind 24 Bits für das
# Netz reserviert. Für Hosts bleiben also 32 - 24 = 8 Bits übrig.
#
# Aufgabenstellung für Azubis:
# 1. Berechnet anhand von 'cidr_prefix' die verbleibenden 'host_bits'.
# 2. Berechnet die Gesamtzahl an IP-Adressen (2 hoch host_bits).
# 3. Berechnet die nutzbaren Host-Adressen (Gesamt minus 2).
# 4. Gebt die Ergebnisse sauber mit f-Strings auf der Konsole aus.
# 5. Bonus-Challenge: Fügt eine Überprüfung hinzu:
#    - Bei /31 gibt es 2 IPs 
#    - Bei /32 gibt es genau 1 Host-Route


# --- Vorgegebenes Starter-Kit ---


ip_gesamt_bits = 32
cidr_prefix = int(input("Geben Sie den CIDR-Prefix ein: "))  # Testet später auch mit 24, 28, 29


print(f"╔ Berechnung für Subnetz /{cidr_prefix} ---")

def berechnung():
    # Schritt 1: Host-Bits ermitteln
    host_bits = ip_gesamt_bits - cidr_prefix


    # TODO 1: Berechnet die Gesamtzahl der IP-Adressen (Potenzoperator ** nutzen)
    # gesamt_ips = ...
    gesamt_ips = 2 ** host_bits

    # TODO 2: Berechnet die nutzbaren Hosts (Netzadresse und Broadcast abziehen)
    # nutzbare_hosts = ...
    nutzbare_hosts = gesamt_ips - 2

    # TODO 3: Gebt das Ergebnis formatiert aus:
    # - Anzahl Host-Bits
    # - Gesamtanzahl IPs
    # - Nutzbare Host-Adressen
    print(f"╠ Anzahl Host-Bits: {host_bits}")
    print(f"╠ Anzahl der Gesamt-IP's: {gesamt_ips}")
    print(f"╚ Anzahl der nutzbaren Hosts: {nutzbare_hosts}")

# TODO 4 (Bonus): Baut eine Bedingung für /31 und /32 ein

if cidr_prefix <= 30 and cidr_prefix >= 0:
    berechnung()
elif cidr_prefix == 31:
    print(f"╠ Anzahl Host-Bits: 1")
    print(f"╠ Anzahl der Gesamt-IP's: 2")
    print(f"╚ Anzahl der nutzbaren Hosts: 2")
elif cidr_prefix == 32:
    print(f"╠ Anzahl Host-Bits: 0")
    print(f"╠ Anzahl der Gesamt-IP's: 1")
    print(f"╚ Anzahl der nutzbaren Hosts: 1")
else:
    print("Fehler | CIDR-Präfix unzulässig!")