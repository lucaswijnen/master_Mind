#!/bin/python3

import random

print("MasterMind")

KLEUREN = ["red", "blue", "yellow", "green", "orange", "purple"]

def generate_Code(length=4):
    return [random.choice(KLEUREN) for _ in range(length)]

def get_Feedback(secret, guess):
    black_Pegs = sum(s == g for s, g in zip(secret, guess))
    secret_Counts = {}
    guess_Counts = {}
    for s, g in zip(secret, guess):
        if s != g:
            secret_Counts[s] = secret_Counts.get(s, 0) + 1
            guess_Counts[g] = guess_Counts.get(g, 0) + 1
    white_Pegs = sum(min(secret_Counts.get(d, 0), guess_Counts.get(d, 0)) for d in guess_Counts)
    return black_Pegs, white_Pegs

def is_Admin():
    wachtwoord = input("Admin toegang? Voer wachtwoord in (of druk Enter om te overslaan): ").strip()
    return wachtwoord.lower() == "admin123"

def play_Mastermind():
    print("Welkom bij Mastermind!")
    print(f"Raad de code van 4 kleuren. Mogelijke kleuren: {', '.join(KLEUREN)}")
    print("Typ 4 kleuren gescheiden door een spatie, bijvoorbeeld: red blue red green")
    print("Je hebt 10 pogingen.")
    secret_Code = generate_Code()
    if is_Admin():
        print(f"[Admin] De geheime code is: {' '.join(secret_Code)}")
    for attempt in range(1, 11):
        valid_Guess = False
        while not valid_Guess:
            invoer = input(f"Poging {attempt}: ").strip().lower()
            guess = invoer.split()
            valid_Guess = len(guess) == 4 and all(g in KLEUREN for g in guess)
            if not valid_Guess:
                print(f"Ongeldige invoer. Gebruik 4 kleuren uit: {', '.join(KLEUREN)}")
        black, white = get_Feedback(secret_Code, guess)
        print(f"Zwarte pinnen: {black}, Witte pinnen: {white}")
        if black == 4:
            print(f"Gefeliciteerd! Je hebt de code geraden: {' '.join(secret_Code)}")
            return
    print(f"Helaas, de juiste code was: {' '.join(secret_Code)}")

if __name__ == "__main__":
    again = 'y'
    while again.lower() == 'y':
        play_Mastermind()
        again = input("Opnieuw spelen (Y/N)? ").strip().lower()