class Karakter:
    def __init__(self,nev:str,rend:str,lezerkard:str,midiklorian:int):
        self.Nev = nev
        self.Rend = rend
        self.Lezerkard = lezerkard
        self.Midiklorian = midiklorian
    def __str__(self):
        return f"{self.Nev:25} | {self.Rend:6} | {self.Lezerkard:6} | {self.Midiklorian}"

#adatok beolvasása fáljból és tárolása objektum listában
Karakterek = []
with open("star-wars.csv","r",encoding="utf-8") as fálj:
    fálj.readline()
    for sor in fálj:
        darabol = sor.split(",")
        peldany = Karakter(darabol[0],darabol[1],darabol[2],int(darabol[3])) 
        Karakterek.append(peldany)

#Listázd ki a jediket, Hány Jedi van ősszesen.
print("\n1.feladat")
jedik_szama = 0
for karakter in Karakterek:
    if karakter.Rend == "Jedi":
        jedik_szama += 1
        print(karakter)
print(f"Jedik száma = {jedik_szama}")

#Melyik Sith rendelkezik a legnagyobb midikloriánszámmal?
print("\n2.feladat")
maxMidiklorian = 0
legerosebbSith = ""
for karakter in Karakterek:
    if karakter.Rend == "Sith" and karakter.Midiklorian>maxMidiklorian:
        maxMidiklorian = karakter.Midiklorian
        legerosebbSith = karakter.Nev

print(f"A Legerősebb Sith: {legerosebbSith}, midiklorian száma: {maxMidiklorian}")

#Kik azok a Jedik, akik piros lézerkardot birtokolnak?
print("\n3.feladat")
for karakter in Karakterek:
    if karakter.Rend == "Jedi" and karakter.Lezerkard == "Piros":
        print(karakter)

#Melyik Jedi rendelkezik a legkisebb midikloriánszámmal?
print("\n4.feladat")
minMidiklorian = 20000
LeggyengébJedi = ""
for karakter in Karakterek:
    if karakter.Rend == "Jedi" and karakter.Midiklorian<minMidiklorian:
        minMidiklorian = karakter.Midiklorian
        LeggyengébJedi = karakter.Nev

print(f"A Leggyengébb Jedi: {LeggyengébJedi}, midiklorian száma: {minMidiklorian}")

#Milyen színű lézerkardja van Ashoka Tanonak?
print("\n5.feladat")
for karakter in Karakterek:
    if karakter.Nev == "Ahsoka Tano":
        print(f"Ashoka lézerkardja: {karakter.Lezerkard}")

#Írj egy függvényt, ami meghíváskor visszaadja az átlagos midikloriánszámot!
print("\n6.feladat")
def atlagmidi():
    midiklorian = []
    for karakter in Karakterek:
        midiklorian.append(karakter.Midiklorian)
    return sum(midiklorian) / len(midiklorian)

#függvény 1 meghivása
print(f"Átlag Midiklorián szám: {atlagmidi():.0f}")

print("\n7.feladat")
def atlagnagyobb(midiatlag,lista):
    for karakter in lista:
        if karakter.Midiklorian > midiatlag:
            print(karakter)

atlagnagyobb(atlagmidi(),Karakterek)