from datetime import datetime, timedelta
import json
import os

# Dizionario alunni in cui verranno inserite tutte le info, verrà convertito in fil JSON
alunni = {}

# Imposto l'ora e il giorno corrente 
ora_di_oggi = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

def genera_numero_matricola (alunni):
    '''Serve a creare un numero matricola in modo progressivo'''
    numero_progressivo = len(alunni) + 1
    numero_matricola = f"{numero_progressivo:03d}"
    matricola = "MAT2025" + numero_matricola
    return matricola


def dizionario_senza_parentesi(diz, livello=0):
    '''Funzione prettamente estetica: serve per non fare vedere le parentesi a terminale quando viene stampato il dizionario'''
    risultato = ""
    indent = "  " * livello  # per indentare a seconda del livello di annidamento
    for chiave, valore in diz.items():
        if isinstance(valore, dict):
            # chiamata ricorsiva per dizionari annidati con indentazione
            risultato += f"{indent}{chiave}:\n"
            risultato += dizionario_senza_parentesi(valore, livello + 1)
        else:
            risultato += f"{indent}{chiave}: {valore}\n"
    return risultato

# Faccio partire un ciclo infinito, che si interrompe con n
while True:
# Menù iniziale
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║          SISTEMA DI TRACCIAMENTO ALUNNI - ITS                 ║")
    print("╚═══════════════════════════════════════════════════════════════╝")
    print("║ a. Inserisci un nuovo alunno\n" \
    "║ b. Visualizza alunni registrati\n" \
    "║ c. Modifica dati alunno\n" \
    "║ d. Elimina alunno")

# Chiedo al utente che comando vuole eseguire
    azione = input("  Digiti un comando: ").lower()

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

        print(f"✅ Alunno '{nome} {cognome}' inserito con successo!")
        print(f"📆 Data creazione: {ora_di_oggi}")

        alunni[matricola] = {"Nome" : nome,
                            "Cognome": cognome,
                             "Email" : email,
                             "Matricola" : matricola,
                             "Data creazione" : {ora_di_oggi}}
        
# Azione b = Visualizza alunni
    if azione == "b":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                       VISUALIZZA ALUNNI                       ║")
        print("╚═══════════════════════════════════════════════════════════════╝")
        print(dizionario_senza_parentesi(alunni))

# Azione c = Modifica alunni
    if azione == "c":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                        MODIFICA  ALUNNI                       ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        print(alunni)
        nome_modifica = input("Che studente desidera modificare?\n(Inserisca esclusivamente il numero matricola del alunno)\n")
        print(alunni[nome_modifica])

        info_modifica = input("Quale informazione desidera modificare?\n").lower()

        if info_modifica == "nome":
            nuovo_nome = input("Inserisca il nuovo nome: ")
            alunni[nome_modifica]["Nome"] = nuovo_nome

        if info_modifica == "cognome":
            nuovo_cognome = input("Inserisca il nuovo cognome: ")
            alunni[nome_modifica]["Cognome"] = nuovo_cognome

        if info_modifica == "email":
            nuova_email = input("Inserisca la nuova email: ")
            alunni[nome_modifica]["Email"] = nuova_email

# Azione d = Elimina alunno
    if azione == "d":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                        ELIMINA  ALUNNI                        ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        eliminare = input("Quale alunno desidera eliminare?\n(Inserisca esclusivamente il numero matricola del alunno)\n")
        del alunni[eliminare]
        print(f"✅ Alunno {eliminare} eliminato correttamente!")
        
        