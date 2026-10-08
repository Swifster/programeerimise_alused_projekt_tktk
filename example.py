import time
import random

# ========================================================
# SÜSTEEMI JA ANDURITE PARAMEETRID
# ========================================================
MAX_SAFE_PRESSURE = 100   # Anduri maksimaalne ohutu piirväärtus (tingühikud / bar)
MOTOR_VOLTAGE = 12        # Mootori toitepinge (12V DC alalisvool)

# Haardeseadme füüsiline olek
is_open_limit_hit = True  # Lõpulüliti (True = haarats toetub täieliku avanemise piirikule)
current_pressure = 0      # Surveanduri hetkenäit
is_holding_object = False # Olekulipp: kas detail on hetkel haaratud

print("=" * 60)
print(" HAARATSI JUHTIMISSÜSTEEM: 12V DC-MOOTOR ILMA ENKOODRITA")
print(f" Toide: {MOTOR_VOLTAGE}V DC | Survekaitse: kuni {MAX_SAFE_PRESSURE} ühikut")
print("=" * 60)


# ========================================================
# 1. MOOTORI TOITE JA ANDURITE JUHTIMISFUNKTSIOONID
# ========================================================

#Mulle meeldib see mõte


def set_motor_power(state):
    """
    12V DC mootori polaarsuse juhtimine läbi H-silla (nt L298N või relee).
    state: 'FORWARD' (sulgemine), 'REVERSE' (avamine), 'STOP' (pingevaba).
    """
    if state == "FORWARD":
        print(f" [MOOTOR] Polaarsus: [ PLUS | MIINUS ] -> Rakendatud +{MOTOR_VOLTAGE}V (Haaramine)")
    elif state == "REVERSE":
        print(f" [MOOTOR] Polaarsus: [ MIINUS | PLUS ] -> Rakendatud -{MOTOR_VOLTAGE}V (Avanemine)")
    else:
        print(" [MOOTOR] Pingevaba: [ 0V | 0V ] -> Ajami seiskamine.")


def read_pressure_sensor(simulated_step):
    """
    Surveanduri küsitlus (tensotakisti või piesoandur).
    Objekti pigistamisel takistus muutub ja anduri näit tõuseb.
    """
    # Enne füüsilist kontakti detailiga (esimesed 3 sammu) survet ei teki
    if simulated_step < 3:
        return 0
    # Objekti puudutamisel hakkab surve astmeliselt suurenema
    return simulated_step * random.randint(12, 18)


# ========================================================
# 2. HAARATSI SULGEMISE JA AVAMISE ALGORITMID
# ========================================================

def close_gripper_to_pressure(target_pressure):
    """Haaratsi sulgemine kuni operaatori määratud surve saavutamiseni."""
    global is_open_limit_hit, current_pressure, is_holding_object

    print(f"\n>>> Haaratsi sulgemise tsükkel. Sihtsurve: {target_pressure} ühikut.")
    is_open_limit_hit = False  # Eemalduti lõpulüliti piirikult
    set_motor_power("FORWARD")

    step = 0
    current_pressure = 0

    # Mootor töötab seni, kuni surve jõuab soovitud sihtväärtuseni
    while current_pressure < target_pressure:
        step += 1
        current_pressure = read_pressure_sensor(step)
        print(f"   Käigusamm #{step} | Surveandur: {current_pressure} / {target_pressure}")

        # Ohutuskontroll: anduri kriitilise piirväärtuse ületamise vältimine
        if current_pressure >= MAX_SAFE_PRESSURE:
            print("   [HOIATUS] Ohtlik survepiir ületatud! Avariiline toite katkestamine!")
            break

        time.sleep(0.3)

    # Sihtsurve saavutatud — mootor lülitatakse koheselt välja
    set_motor_power("STOP")
    is_holding_object = True
    print(f"[OK] Haaramine lõpetatud! Haarats on fikseeritud näidul {current_pressure} ühikut.\n")


def open_gripper_to_limit():
    """Haaratsi avamine kuni mehaanilise lõpulüliti rakendumiseni."""
    global is_open_limit_hit, current_pressure, is_holding_object

    print("\n>>> Käsk haaratsi avamiseks. 12V polaarsuse reverteerimine...")
    set_motor_power("REVERSE")
    current_pressure = 0
    is_holding_object = False

    # Liikumise emuleerimine tagasi füüsilise piirikuni (lõpulülitini)
    steps_to_home = 4
    for i in range(steps_to_home):
        print(f"   Haaratsipõskede avanemine... Lõpulüliti olek: {is_open_limit_hit}")
        time.sleep(0.25)

    # Haarats jõudis piirikuni ja vajutas mehaanilist lülitit
    is_open_limit_hit = True
    print(f"   [KLÕPS] Lõpulüliti aktiveeritud! Piiriku signaal = {is_open_limit_hit} (True).")

    # Lõpulüliti vajutus lülitab mootori viivitamatult välja
    set_motor_power("STOP")
    print("[OK] Haardeseadis on täielikult avatud ja valmis järgmiseks detailiks.\n")


# ========================================================
# 3. PEAMENÜÜ (OPERAATORI JUHTPULT)
# ========================================================

while True:
    print("--------------------------------------------------")
    print(" HAARDESEADME JUHTIMISMENÜÜ:")
    print(" 1. Haara detail kuni määratud surve saavutamiseni")
    print(" 2. Ava haarats (kuni lõpulülitini)")
    print(" 3. Kontrolli andurite diagnostikaolekut")
    print(" 4. Välju programmist")
    print("--------------------------------------------------")

    choice = input("Valige tegevus (1-4): ").strip()

    if choice == "1":
        if is_holding_object:
            print("[VIGA] Detail on juba haaratud! Esmalt avage haarats (valik 2).")
            continue

        raw_val = input(f"Sisestage sihtsurve (10-{MAX_SAFE_PRESSURE}): ")
        if not raw_val.isdigit():
            print("[VIGA] Sisestage positiivne täisarv!")
            continue

        target = int(raw_val)
        if target < 10 or target > MAX_SAFE_PRESSURE:
            print(f"[VIGA] Surve peab jääma vahemikku 10..{MAX_SAFE_PRESSURE}!")
            continue

        close_gripper_to_pressure(target)

    elif choice == "2":
        if is_open_limit_hit:
            print("[INFO] Haarats asub juba äärmises avatud asendis (lõpulüliti on vajutatud).")
        else:
            open_gripper_to_limit()

    elif choice == "3":
        print("\n--- SÕLME DIAGNOSTIKA ---")
        print(f"• Surveandur: {current_pressure} ühikut")
        print(f"• Täieliku avanemise lõpulüliti: {is_open_limit_hit}")
        print(f"• Objekt on haaratud: {is_holding_object}")
        print(f"• Mootori pinge: 0V (ajam on ooteolekus)\n")

    elif choice == "4":
        set_motor_power("STOP")
        print("[SÜSTEEM] Sõlme toide välja lülitatud. Programm on lõpetatud.")
        break

    else:
        print("[VIGA] Vigane valik! Sisestage number vahemikus 1 kuni 4.")