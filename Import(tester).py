#Test kod za datoteku import.py
#Samo sam uzeo kod i mjenjao podatke u ulaznoj datoteci - pubkviz.txt
#Izbacilo ovo:#Kod vam ne radi evo sta mi ispise : Traceback (most recent call last):
  #File "C:/Users/jakov/OneDrive/Radna površina/Informatika projekt/Import.py", line 9, in <module>
    #imena = [ime.strip() for ime in dijelovi[1].split(",")]
#IndexError: list index out of range

Tim 1 Ljubljan Milošević,  Jadran Zec, Luka Ivanda
nije uopće ispisalo tim 1 kad sam maknuo dvotočku - profesor je reko da možemo pitat korsinika da popravi kod

Tim 1: Ljubljan Milošević,,  Jadran Zec, Luka Ivanda
dupli zarez ispisuje normalno rješenje

Tim 1: Ljubljan Milošević,   Jadran Zec, Luka Ivanda
dupli razmak isto ispisuje rješenje normalno kako treba

Tim 1: Ljubljan Milošević  Jadran Zec, Luka Ivanda
maknuo sam zarez nakon provg prezimena i ispisalo je prva dva člana kao kapetane umjesto samo prvog - profesor je reko da možemo pitat korsinika da popravi kod

Tim 1:: Ljubljan Milošević, Jadran Zec, Luka Ivanda
sa dvije dvotočke ispisalo je dvotočku sa imenom prvog člana , ": Ljubljan Milošević"

Tim 1: Ljubljan Milošević, Jadran Zec, Luka Ivanda,
zarez iza zadnjeg imena ispisuje normalno rješenje


Tim 1: Ljubljan Milošević, Jadran Zec, Luka Ivanda

Tim 2: Jadranka Ilić, Vuk Ziber, Jona Benkotić
razmak između dva reda normalno ispisuje rješenje

