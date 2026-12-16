
with open("pubkviz.txt", "rt", encoding="utf-8") as datoteka:
    sadržaj = datoteka.readlines()

timovi = {}
rezultati = {}
trenutno_kolo = ""

for red in sadržaj:
    red2 = red.strip()

    # odvajanje praznih redova zbog izgleda i snalazenja
    if red2 == "":
        continue

    dijelovi = red2.split(":", 1)

    if red2.lower().startswith("kolo"):
        trenutno_kolo = red2.replace(":", "").strip()
        rezultati[trenutno_kolo] = {}

    else:
        naziv = dijelovi[0].strip()
        podatak = dijelovi[1].strip()

        if trenutno_kolo == "":
            imena = [ime.strip() for ime in podatak.split(",")]
            timovi[naziv] = imena

        else:
            bodovi = int(podatak.split()[0])
            rezultati[trenutno_kolo][naziv] = bodovi


for naziv, imena in timovi.items():
    print(naziv, "=", imena)
    print("Kapetan:", imena[0])


# ispis rezultata svakog pojedinacnog kola
for kolo in rezultati:
    print("\nREZULTATI", kolo)

    for naziv in timovi:
        if naziv in rezultati[kolo]:
            print(naziv, "-", rezultati[kolo][naziv], "bodova")


# ukupni rezultati svih kola
print("\nUKUPNI REZULTATI SVIH KOLA")

ukupno_timova = {}

for naziv in timovi:
    ukupno_timova[naziv] = 0

    print("\n" + naziv)

    for kolo in rezultati:
        if naziv in rezultati[kolo]:
            bodovi = rezultati[kolo][naziv]
            ukupno_timova[naziv] += bodovi

            print(kolo, "-", bodovi, "bodova")

    print("UKUPNO:", ukupno_timova[naziv], "bodova")
