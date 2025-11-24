import datetime 
import re
import json

def creazione_numero_matricola():
    '''Serve a creare un numero matricola in modo progressivo'''
    prefisso = "MAT2025"
    lunghezza_progressiva = 4
    numero_matricola = str.zfill(lunghezza_progressiva)
    return prefisso + numero_matricola
    


# Dizionario alunni in cui verranno inserite tutte le info, verrà convertito in fil JSON
alunni = {}
# Menù iniziale
print("╔═══════════════════════════════════════════════════════════════╗")
print("║          SISTEMA DI TRACCIAMENTO ALUNNI - ITS                 ║")
print("╚═══════════════════════════════════════════════════════════════╝")
print("║ a. Inserisci un nuovo alunno\n║ b. Visualizza alunni registrati\n║ c. Modifica dati alunno\n║ d. Elimina alunno")

# Chiedo al utente che comando vuole eseguire
azione = input("  Digita un comando: ")

# Azione a = Inserisci alunno
if azione == "a":
    print("╔═══════════════════════════════════════════════════════════════╗")
    print("║                   INSERISCI NUOVO ALUNNO                      ║")
    print("╚═══════════════════════════════════════════════════════════════╝")

    nome = input("Nome: ")
    cognome = input("Cognome: ")
    email = input("Email: ")
    num_mat = creazione_numero_matricola()
    print(f"Numero matricola: {num_mat}")

    alunni[nome] = {"Nome" : nome,
                    "Cognome": cognome,
                    "Email" : email,
                    "Numero matricola" : num_mat}
    
    
    
