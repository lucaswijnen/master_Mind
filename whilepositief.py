#!/usr/bin/env python3
 
# Vraag de gebruiker steeds om een getal, totdat 0 wordt ingevoerd
while True:
    getal = int(input("Voer een getal in (0 om te stoppen): "))
    if getal == 0:
        print("Einde!")
        break  # Stop de lus als het getal 0 is
    if getal > 0:
        print("Dat is een positief getal!")
    else:
        print("Kleiner")
