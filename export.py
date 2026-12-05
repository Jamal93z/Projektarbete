import csv
import sqlite3

def exportera_csv():

    try:

        conn = sqlite3.connect("event.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM deltagare")

        deltagare = cursor.fetchall()

        with open("deltagare.csv", "w", newline="") as fil:

            writer = csv.writer(fil)

            writer.writerow(["ID", "Namn", "Aktivitet"])

            for person in deltagare:
                writer.writerow(person)

        conn.close()

        print("CSV-fil skapad!")

    except Exception as fel:
        print("Fel:", fel)