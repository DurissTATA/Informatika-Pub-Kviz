# import
with open ("pubkviz.txt", "rt", encoding = "utf-8") as datoteka:
    sadržaj = datoteka.readlines()

timovi = {}
for red in sadržaj:
    red2 = red.strip()
    dijelovi = red2.split(":")
    naziv = dijelovi[0].strip()
    imena = [ime.strip() for ime in dijelovi[1].split(",") ]
    timovi[naziv] = imena

for naziv, imena in timovi.items():
    print(naziv, "=", imena)
    print("Kapetan: ", imena[0])
    

    

