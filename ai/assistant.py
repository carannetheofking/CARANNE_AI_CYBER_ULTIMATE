

import os
import math
from datetime import datetime
from colorama import Fore, Style

def assistant():
    os.system("clear")

    print(Fore.CYAN + "================================")
    print(Fore.GREEN + "      CARANNE AI ASSISTANT")
    print(Fore.CYAN + "================================")
    print(Fore.YELLOW + "Bonjour Caranne Kevine !")
    print("Je suis ton assistant personnel.")
    print("--------------------------------")
    print("Commandes disponibles :")
    print("bonjour - Salutation")
    print("heure - Heure actuelle")
    print("date - Date actuelle")
    print("calcul - Calculatrice")
    print("aide - Afficher les commandes")
    print("retour - Menu principal")
    print("================================")

    while True:
        message = input(Fore.YELLOW + "\nCaranne > ").lower().strip()

        if message == "bonjour":
            print(Fore.GREEN + "CARANNE AI : Bonjour Caranne !")

        elif message == "heure":
            print("Heure :", datetime.now().strftime("%H:%M:%S"))

        elif message == "date":
            print("Date :", datetime.now().strftime("%d/%m/%Y"))

        elif message == "calcul":
            try:
                nombre1 = float(input("Premier nombre : "))
                operation = input("Operation (+, -, *, /) : ")
                nombre2 = float(input("Deuxieme nombre : "))

                if operation == "+":
                    resultat = nombre1 + nombre2
                elif operation == "-":
                    resultat = nombre1 - nombre2
                elif operation == "*":
                    resultat = nombre1 * nombre2
                elif operation == "/" and nombre2 != 0:
                    resultat = nombre1 / nombre2
                else:
                    print(Fore.RED + "Operation invalide.")
                    continue

                print(Fore.GREEN + "Resultat :", resultat)

            except ValueError:
                print(Fore.RED + "Entre un nombre valide.")

        elif message == "aide":
            print("bonjour, heure, date, calcul, aide, retour")

        elif message == "retour":
            print(Fore.GREEN + "A bientot Caranne !")
            break

        else:
            print(Fore.RED + "Je ne connais pas encore cette commande.")

