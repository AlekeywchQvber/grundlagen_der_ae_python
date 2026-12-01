# IMPULS 3: DER SERVICE-STATUS-REPORTER
# Ziel: Eine wiederverwendbare Funktion zur Statusprüfung schreiben und die Ergebnisse
#       in eine Report-Datei sichern.
# Zeitansatz: ca. 20-30 Minuten
#
# Aufgabenstellung für Azubis:
# 1. Schreibt eine Funktion evaluate_service(service_name, is_running, restart_count):
#    - Wenn der Dienst läuft  und restart_count 0 ist -> Status "HEALTHY"
#    - Wenn der Dienst läuft, aber restart_count > 0 -> Status "DEGRADED"
#    - Wenn der Dienst nicht läuft -> Status "CRITICAL"
#    - Die Funktion soll einen formatierten String zurückgeben:
#      "[STATUS] {service_name} (Neustarts: {restart_count})"
# 2. Öffnet die Datei "service_report.txt" im Schreibmodus ("w").
# 3. Ruft die Funktion für jeden Dienst in der Liste auf, gebt das Ergebnis auf der
#    Konsole aus und schreibt jede Zeile in die Textdatei.
# 4. Vergesst nicht, die Datei am Ende ordnungsgemäß zu schließen!


# --- Vorgegebenes Starter-Kit ---


services = [
    {"name": "nginx",       "running": True,  "restarts": 0},
    {"name": "postgresql",  "running": True,  "restarts": 3},
    {"name": "redis",       "running": False, "restarts": 5},
    {"name": "docker",      "running": True,  "restarts": 0},
]


# TODO 1: Definiert die Funktion evaluate_service(...)
# def evaluate_service(service_name, is_running, restart_count):
#     ...
#     return ergebnis_text
def evaluate_service(service_name, is_running, restart_count):
    if is_running and restart_count==0:
        ergebnis_text = f"[HEALTHY] {service_name} (Neustarts: {restart_count})"
    elif is_running and restart_count>0:
        ergebnis_text = f"[DEGRADED] {service_name} (Neustarts: {restart_count})"
    else:
        ergebnis_text = f"[CRITICAL] {service_name} (Neustarts: {restart_count})"
    return ergebnis_text

# TODO 2: Öffnet die Datei 'service_report.txt' zum Schreiben
# datei = open(...)
datei = open("data/service_report.txt","w")

# TODO 3: Iteriert über die Liste 'services', ruft eure Funktion auf
#         und schreibt das Ergebnis in die Datei.
for service in services:
    datei.write(evaluate_service(service["name"],service["running"],service["restarts"]) + "\n")

# TODO 4: Schließt die Datei

datei.close()