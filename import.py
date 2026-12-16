# import
with open ("pubkviz.txt", "rt", encoding = "utf-8") as datoteka:
    sadržaj = datoteka.readlines()

timovi = {}
for red in sadržaj:
    red2 = red.strip()
    if not red2 or ":" not in red2:
        continue
    dijelovi = red2.split(":",1)
    naziv = dijelovi[0].strip()
    imena = [ime.strip() for ime in dijelovi[1].split(",") if ime.strip() ]
    if naziv and imena:
        timovi[naziv] = imena

for naziv, imena in timovi.items():
    print(naziv, "=", imena)
    print("Kapetan: ", imena[0])
    # popravljen kod, provjeri

#Tim 1:: Ljubljan Milošević, Jadran Zec, Luka Ivanda
#sa dvije dvotočke ispisalo je dvotočku sa imenom prvog člana , ": Ljubljan Milošević"
#Tino popravi ovo, od svega šta sam testiro ovo je jedino šta nije ispisalo kako treba, a ostalo možemo pitat korisnika da popravi pogledaj ovaj tester file
    
#Kod vam ne radi evo sta mi ispise : Traceback (most recent call last):
  #File "C:/Users/jakov/OneDrive/Radna površina/Informatika projekt/Import.py", line 9, in <module>
    #imena = [ime.strip() for ime in dijelovi[1].split(",")]
#IndexError: list index out of range
    

