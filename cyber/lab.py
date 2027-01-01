
import os
import socket
import subprocess
from colorama import Fore, init

init(autoreset=True)

def laboratoire():
    while True:
        os.system("clear")

        print(Fore.CYAN + "================================")
        print(Fore.GREEN + "       CARANNE CYBER LAB")
        print(Fore.CYAN + "================================")
        print("1. Verifier Internet")
        print("2. Informations DNS")
        print("3. Nom du telephone")
        print("4. Adresse IP locale")
        print("5. Tester une connexion reseau")
        print("6. Retour")
        print("================================")

        choix = input(Fore.YELLOW + "\nCyber > ")

        if choix == "1":
            try:
                socket.create_connection(
                    ("1.1.1.1", 443), timeout=5
                ).close()
                print(Fore.GREEN + "Internet disponible.")
            except OSError:
                print(Fore.RED + "Internet indisponible.")

        elif choix == "2":
            try:
                print("DNS example.com :",
                      socket.gethostbyname("example.com"))
            except OSError:
                print(Fore.RED + "Erreur DNS.")

        elif choix == "3":
            print("Nom du telephone :", socket.gethostname())

        elif choix == "4":
            try:
                connexion = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                connexion.connect(("1.1.1.1", 80))
                print("Adresse IP locale :", connexion.getsockname()[0])
                connexion.close()
            except OSError:
                print(Fore.RED + "Adresse IP indisponible.")

        elif choix == "5":
            adresse = input("Adresse a tester : ").strip()

            if not adresse or any(c.isspace() for c in adresse):
                print(Fore.RED + "Adresse invalide.")
            else:
                try:
                    resultat = socket.gethostbyname(adresse)
                    print(Fore.GREEN + "Adresse resolue :", resultat)
                except OSError:
                    print(Fore.RED + "Impossible de resoudre cette adresse.")

        elif choix == "6":
            break

        else:
            print(Fore.RED + "Choix invalide.")

        if choix != "6":
            input("\nEntree pour continuer...")

