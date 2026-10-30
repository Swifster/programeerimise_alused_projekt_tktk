
# ==================================================================
# 1. INSTRUMENDID
# ==================================================================

import time
import random

# ==================================================================
# 2. SÜSTEEMI PARAMEETRID
# ==================================================================

MAX_PRESSURE = 100    # Anduri maksimaalne piirväärtus (lihtsalt number)
MIN_PRESSURE = 0      # Anduri minimaale piirväärtus (lihtsalt number)

is_open = True    # Lõpulüliti (True = haarats on täiesti avatud ja lõpulüliti on rakendatud, signaal jõuab kontrollerile)
is_closed = False   # Olekulipp: kas detail on hetkel haaratud

print("=" * 60)
print("- HAARATS SURVEKONTROLLERIGA -")
print("=" * 60)

# ===================================================================
# 3. SÜSTEEMI JUHTIMISFUNKTSIOONID 
# ===================================================================

## ELEKTRI MOOTORI TÖÖ ##
def set_motor_power(state):
    if state == "FORWARD":
        print("Mootor sulgeb haaratsi kokku")
    elif state == "REVERSE": 
        print("Mootor avab haaratsi")
    else:
        print("Mootor STOP")

## SURVEANDURI SIMULATSIOON ##
def pressure_sensor(simulated_step):
    return simulated_step * random.randint(5,10)

## HAARATSI SULGEMISE JA AVAMISE ALGORITMID ##
# Haaratsi sulgemine #
def close_gripper(sisestatud_surve):
    global is_open, is_closed, current_pressure
    is_open = False; is_closed = False; current_pressure = 0

    set_motor_power("FORWARD")

    step = 0
    # Simmuleerime mootori tööd, kuni surve jõuab soovitud sihtväärtuseni
    while current_pressure < sisestatud_surve:
        step = step + 1
        current_pressure = pressure_sensor(step)
        print(f" Käigusamm #{step} | Surveandur: {current_pressure} | {sisestatud_surve}")

        if current_pressure >= MAX_PRESSURE:
            print(" [HOIATUS] Ohtlik survepiir ületatud! Avariiline toite katkestamine!")
            break
        time.sleep(0.3) # Lisame väikese viivituse reaalsuse simulatsiooniks
    set_motor_power("Mootor STOP")
    is_closed = True
    print(f" Haaramine lõpetatud! Haarats on fikseeritud näidul {current_pressure}.")

# Haaratsi avamine #
def open_gripper():
    global is_open, current_pressure, is_closed
    current_pressure = 0; is_open = False; is_closed = False

    set_motor_power("REVERSE")

    # Lõpulüliti vajutus lülitab mootori viivitamatult välja
    set_motor_power("STOP")
    print(" Haardeseadis on täielikult avatud ja valmis järgmiseks detailiks.")

    time.sleep(0.3) # Lisame väikese viivituse reaalsuse simulatsiooniks

# ===================================================================
# 4. SÜSTEEMI JUHTIMINE
# ===================================================================

while True:
    print("--------------------------------------------------")
    print(" HAARDESEADME JUHTIMISMENÜÜ:")
    print(" 1. Haara detail kuni määratud surve saavutamiseni")
    print(" 2. Ava haarats (kuni lõpulülitini)")
    print(" 3. Välju programmist")
    print("--------------------------------------------------")

    choice = input("Valige tegevus (1-3): ").strip()

    if choice == "1":
        if is_closed:
            print("[VIGA] Detail on juba haaratud! Esmalt avage haarats (valik 2).")
            continue
        raw_val = input(f"Sisestage sihtsurve (10-{MAX_PRESSURE}): ")
        target = int(raw_val)
        close_gripper(target)

    elif choice == "2":
        if is_open:
            print("[INFO] Haarats asub juba äärmises avatud asendis (lõpulüliti on vajutatud).")
        else:
            open_gripper()

    elif choice == "3":
        set_motor_power("STOP")
        print("[SÜSTEEM] Sõlme toide välja lülitatud. Programm on lõpetatud.")
        break