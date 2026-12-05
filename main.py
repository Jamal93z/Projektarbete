from databasmodul import *
from export import *

skapa_databas()

while True:

    print(" Eventplaneraren ")
    print("1. Lägg till event")
    print("2. Visa event")
    print("3. Lägg till deltagare")
    print("4. Visa deltagare")
    print("5. Ta bort deltagare")
    print("6. Exportera till CSV")
    print("7. Avsluta")

    val = input("Välj alternativ: ")

    if val == "1":
        lagg_till_event()

    elif val == "2":
        visa_event()

    elif val == "3":
        lagg_till_deltagare()

    elif val == "4":
        visa_deltagare()

    elif val == "5":
        ta_bort_deltagare()

    elif val == "6":
        exportera_csv()

    elif val == "7":
        print("Programmet avslutas.")
        break

    else:
        print("Ogiltigt val.")

