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
    
#Kod vam ne radi evo sta mi ispise : Traceback (most recent call last):
  #File "C:/Users/jakov/OneDrive/Radna površina/Informatika projekt/Import.py", line 9, in <module>
    #imena = [ime.strip() for ime in dijelovi[1].split(",")]
#IndexError: list index out of range
    

