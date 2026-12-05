import sqlite3

def skapa_databas():

    try:

        conn = sqlite3.connect("event.db")

        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS event (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            namn TEXT,
            datum TEXT,
            plats TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS deltagare (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            namn TEXT,
            aktivitet TEXT
        )
        """)

        conn.commit()
        conn.close()

        print("Databasen skapad")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


def lagg_till_event():

    try:

        namn = input("Ange eventnamn: ")
        datum = input("Ange datum: ")
        plats = input("Ange plats: ")

        conn = sqlite3.connect("event.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO event (namn, datum, plats) VALUES (?, ?, ?)",
            (namn, datum, plats)
        )

        conn.commit()
        conn.close()

        print("Event sparat!")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


def visa_event():

    try:

        conn = sqlite3.connect("event.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM event")

        event = cursor.fetchall()

        for e in event:
            print(e)

        conn.close()

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


def lagg_till_deltagare():

    try:

        namn = input("Ange deltagarens namn: ")
        aktivitet = input("Ange aktivitet: ")

        conn = sqlite3.connect("event.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO deltagare (namn, aktivitet) VALUES (?, ?)",
            (namn, aktivitet)
        )

        conn.commit()
        conn.close()

        print("Deltagare sparad!")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)


def visa_deltagare():

    try:

        conn = sqlite3.connect("event.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM deltagare")

        deltagare = cursor.fetchall()

        for person in deltagare:
            print(person)

        conn.close()

    except sqlite3.Error as fel:
        print("Databasfel:", fel)
        

def ta_bort_deltagare():

    try:

        id_nummer = int(input("Ange ID på deltagaren som ska tas bort: "))

        conn = sqlite3.connect("event.db")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM deltagare WHERE id = ?",
            (id_nummer,)
        )

        conn.commit()
        conn.close()

        print("Deltagare borttagen!")

    except ValueError:
        print("Du måste ange ett nummer.")

    except sqlite3.Error as fel:
        print("Databasfel:", fel)