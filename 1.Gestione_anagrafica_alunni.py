from datetime import datetime, timedelta
import json
import os

# Dizionario alunni in cui verranno inserite tutte le info, verrà convertito in fil JSON
alunni = {}

# Salvo la lista alunni in un file JSON
with open ('alunni.json', 'w') as filejson:
    json.dump(alunni, filejson, indent= 4)


def genera_numero_matricola (alunni):
    '''Serve a creare un numero matricola in modo progressivo'''
    numero_progressivo = len(alunni) + 1
    numero_matricola = f"{numero_progressivo:03d}"
    matricola = "MAT2025" + numero_matricola
    return matricola


# Faccio partire un ciclo infinito, che si interrompe con n
while True:
# Menù iniziale
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║          SISTEMA DI TRACCIAMENTO ALUNNI - ITS                 ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print("║ a. Inserisci un nuovo alunno\n║ b. Visualizza alunni registrati\n║ c. Modifica dati alunno\n║ d. Elimina alunno")

# Chiedo al utente che comando vuole eseguire
    azione = input("  Digita un comando: ").lower()

# Azione a = Inserisci alunno
    if azione == "a":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                    INSERISCI NUOVO ALUNNO                     ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        nome = input("Nome: ")
        cognome = input("Cognome: ")
        email = input("Email: ")
        matricola = genera_numero_matricola(alunni)
        print(f"Matricola: {matricola}")

        alunni[matricola] = {"Nome" : nome,
                            "Cognome": cognome,
                             "Email" : email,
                             "Matricola" : matricola}
        
# Azione b = Visualizza alunni
    if azione == "b":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                       VISUALIZZA ALUNNI                       ║")
        print("╚═══════════════════════════════════════════════════════════════╝")
        for key, value in alunni.items():
            print(f"{key} : {value}")

# Azione c = Modifica alunni
    if azione == "c":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                        MODIFICA  ALUNNI                       ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        print(alunni)
        nome_modifica = input("Che studente desidera modificare?\n")
        print(alunni[nome_modifica])

        info_modifica = input("Quale informazione desidera modificare?\n").lower()

        if info_modifica == "nome":
            nuovo_nome = input("Inserisca il nuovo nome: ")
        if info_modifica == "cognome":
            nuovo_cognome = input("Inserisca il nuovo cognome: ")
        if info_modifica == "email":
            nuova_email = input("Inserisca la nuova email: ")

# Azione d = Elimina alunno
    if azione == "d":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                        ELIMINA  ALUNNI                        ║")
        print("╚═══════════════════════════════════════════════════════════════╝")
        eliminare = input("Quale alunno desidera eliminare?\n")
        sicuro = input("Azione irreversibile, è sicuro della sua scelta?\n").lower()
        if sicuro == "si":
            del alunni[eliminare]
        if sicuro == "no":
            pass
        