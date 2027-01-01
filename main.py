
import os
import platform
import socket
import shutil
from datetime import datetime
from colorama import Fore, Style, init

from ai.assistant import assistant
from cyber.lab import laboratoire

init(autoreset=True)

BLEU = Fore.CYAN
VERT = Fore.GREEN
JAUNE = Fore.YELLOW
ROUGE = Fore.RED
BLANC = Fore.WHITE

def informations_systeme():
    os.system("clear")
    print(BLEU + "================================")
    print("       INFORMATIONS SYSTEME")
    print("================================")

    print("Systeme :", platform.system())
    print("Appareil :", platform.machine())
    print("Python :", platform.python_version())

    try:
        memoire = shutil.disk_usage("/")
        print("Stockage total :", round(memoire.total / 1024**3, 2), "Go")
        print("Stockage utilise :", round(memoire.used / 1024**3, 2), "Go")
        print("Stockage libre :", round(memoire.free / 1024**3, 2), "Go")
    except OSError:
        print(ROUGE + "Stockage indisponible.")

    try:
        adresse = socket.gethostbyname(socket.gethostname())
        print("Adresse IP locale :", adresse)
    except OSError:
        print(ROUGE + "Adresse IP indisponible.")

    input("\nEntree pour continuer...")

def afficher_menu():
    os.system("clear")

    print(BLEU + "=============================================")
    print(VERT + "       CARANNE AI CYBER ULTIMATE")
    print(BLEU + "=============================================")
    print(JAUNE + "Createur : Caranne Kevine")
    print("Date :", datetime.now().strftime("%d/%m/%Y"))
    print(BLEU + "---------------------------------------------")
    print(VERT + "1. Assistant IA")
    print(VERT + "2. Laboratoire Cyber")
    print(VERT + "3. Informations systeme")
    print(ROUGE + "4. Quitter")
    print(BLEU + "=============================================")

def main():
    while True:
        afficher_menu()
        choix = input(JAUNE + "Caranne > " + BLANC)

        if choix == "1":
            assistant()
        elif choix == "2":
            laboratoire()
        elif choix == "3":
            informations_systeme()
        elif choix == "4":
            print(VERT + "Au revoir Caranne !")
            break
        else:
            print(ROUGE + "Choix invalide.")
            input("Entree pour continuer...")

if __name__ == "__main__":
    main()

