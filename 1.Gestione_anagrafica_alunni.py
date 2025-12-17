from datetime import datetime, timedelta
import json
import os
from colorama import init, Fore, Back, Style

# per far funzionare la libreria colorama
init()

# Dizionario alunni in cui verranno inserite tutte le info, verrà convertito in file JSON
alunni = {}

# Dizionario per i compiti
compiti = {}

# Imposto l'ora e il giorno corrente 
def timestamp ():
   '''Serve a salvare la data e l'ora esatta'''
   now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
   return now

def pulisci_schermo():
    '''Serve a pulire lo schermo a terminale'''
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def genera_numero_matricola (alunni):
    '''Serve a creare un numero matricola in modo progressivo'''
    numero_progressivo = len(alunni) + 1
    numero_matricola = f"{numero_progressivo:03d}"
    matricola = "MAT2025" + numero_matricola
    return matricola

def genera_numero_task (compiti):
    '''Serve a creare un numero task in modo progressivo'''
    numero_progressivo = len(compiti) + 1
    numero_task = f"{numero_progressivo:03d}"
    task = "TASK" + numero_task
    return task

def dizionario_senza_parentesi(diz, livello=0):
    '''Funzione prettamente estetica: serve per non fare vedere 
    le parentesi a terminale quando viene stampato il dizionario'''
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

def media_voti (matricola):
    '''Funzione per filtrare i compiti del dizionario "compiti" tramite 
    il numero Matricola e calcolare la media dei voti'''
    compiti_studente = [compiti for compiti in compiti.values() if compiti["Matricola"] == matricola and 
                        compiti ["Stato"]== "Registrato"]
    
    voti = [float(compiti["Voto"]) for compiti in compiti_studente]
    return sum(voti) / len(voti)

def voto_max_min(matricola):
    '''Funzione per filtrare i compiti del dizionario "compiti" tramite 
    il numero Matricola e calcolare numero massimo e minimo'''
    voto = [float(compiti["Voto"]) for compiti in compiti.values() if compiti ["Matricola"] == matricola and
            compiti["Stato"] == "Registrato"]
    
    return max(voto), min(voto)

def progressione_voti(matricola):
    '''Funzione per ordinare i voti assegnati in ordine cronologico'''
    compiti_crono = [(compiti["Data assegnazione"], float(compiti["Voto"]), compiti["ID"])
                      for compiti in compiti.values() if compiti ["Matricola"] == matricola and
            compiti["Stato"] == "Registrato"]
    
    compiti_crono.sort(key=lambda x: x[0])

    print("Voto\t\tTask\t\tData")
    print("-"* 48)
    for data, voto, task in compiti_crono:
        print(f"{voto:4.1f}\t\t{task}\t\t{data[:16]}")

    return 

    return studenti_ordinati
# Faccio partire un ciclo infinito, che si interrompe con n
while True:
# Sistema di persistenza dati:
# Controllo se esiste un file JSON con i dati degli alunni, se si legge il file e riprende quei dati
    if os.path.exists('alunni.json') and os.path.getsize('alunni.json') > 0:
        with open ('alunni.json', "r") as filejson:
            alunni = json.load(filejson)
# Se non esiste, creo un dizionario vuoto
    else:
        alunni = {}

#Controllo se esiste un file JSON con la lista delle task assegnate  
    if os.path.exists('compiti.json') and os.path.getsize('compiti.json') > 0:
        with open ('compiti.json', "r") as filejson:
            compiti = json.load(filejson)
    else:
        compiti = {}

# Menù iniziale
    print(
    "╔═══════════════════════════════════════════════════════════════╗\n"
    "║          SISTEMA DI TRACCIAMENTO ALUNNI - ITS                 ║\n"
    "╠═══════════════════════════════════════════════════════════════╣\n"
    "║ a. Inserisci un nuovo alunno\t\t\t\t\t║\n" \
    "║ b. Visualizza alunni registrati\t\t\t\t║\n" \
    "║ c. Modifica dati alunno\t\t\t\t\t║\n" \
    "║ d. Elimina alunno\t\t\t\t\t\t║\n" \
    "║ e. Assegna compito a studente\t\t\t\t\t║\n" \
    "║ f. Registra valutazione\t\t\t\t\t║\n" \
    "║ g. Visualizza compiti di uno studente\t\t\t\t║\n" \
    "║ h. Visualizza statistiche alunno\t\t\t\t║\n" \
    "║ i. Ranking alunni per media voti\t\t\t\t║\n" \
    "║ j. Report compiti non completati\t\t\t\t║\n" \
    "║ k. Salva dati (backup)\t\t\t\t\t║\n" \
    "║ l. Carica dati\t\t\t\t\t\t║\n" \
    "║ m. Visualizza menù\t\t\t\t\t\t║\n" \
    "║ n. Esci\t\t\t\t\t\t\t║\n"
    "╚═══════════════════════════════════════════════════════════════╝")

# Chiedo al utente che comando vuole eseguire
    azione = input("  🗿 Digiti un comando: ").lower()

    pulisci_schermo()

# Azione a = Inserisci alunno
    if azione == "a":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                    INSERISCI NUOVO ALUNNO                     ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        nome = input(Fore.BLUE + "✍️  Nome: " + Style.RESET_ALL)
        cognome = input("👉 Cognome: ")
        email = input(Fore.RED + "✌️  Email: " + Style.RESET_ALL)
        matricola = genera_numero_matricola(alunni)
        print(Fore.GREEN +  f"📈 Matricola: {matricola}" + Style.RESET_ALL)

        print(f"✅ Alunno '{nome} {cognome}' inserito con successo!")
        print(f"📆 Data creazione: {timestamp()}")

# Creo un dizionario annidato con tutte le info degli alunni
        alunni[matricola] = {"Nome" : nome,
                            "Cognome": cognome,
                             "Email" : email,
                             "Matricola" : matricola,
                             "Data creazione" : timestamp(),
                             "Ultima modifica" : timestamp(),
                             "Compiti assegnati" : 0,
                             "Compiti completati" : 0}
        
# Aggiungo gli alunni in un file JSON
        with open ("alunni.json", "w") as filejson:
            json.dump(alunni, filejson, indent=4)
        
# Azione b = Visualizza alunni
    if azione == "b":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                       VISUALIZZA ALUNNI                       ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        domanda = input("🔎 Vuole visualizzare tutti gli alunni presenti nel registro o vuole visualizzarne uno in particolare?\n"
                        "Digiti 'Tutti' per visualizzarli tutti o inserisca il numero matricola di un singolo studente\n")
        
        if domanda == "Tutti" or domanda == "tutti":
            print(dizionario_senza_parentesi(alunni))

        if domanda in alunni:
            print(dizionario_senza_parentesi(alunni[domanda]))


# Azione c = Modifica alunni
    if azione == "c":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                        MODIFICA  ALUNNI                       ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        print(dizionario_senza_parentesi(alunni))

        nome_modifica = input("👀 Che studente desidera modificare?\n" 
                              "(Inserisca esclusivamente il numero matricola del alunno)\n")
        print(dizionario_senza_parentesi(alunni[nome_modifica]))

        info_modifica = input("ℹ️ Quale informazione desidera modificare?\n").lower()

        if info_modifica == "nome":
            nuovo_nome = input("✍️ Inserisca il nuovo nome: ")
            alunni[nome_modifica]["Nome"] = nuovo_nome
            alunni[nome_modifica] ["Ultima modifica"] = timestamp()

            with open ("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

        if info_modifica == "cognome":
            nuovo_cognome = input("👉 Inserisca il nuovo cognome: ")
            alunni[nome_modifica]["Cognome"] = nuovo_cognome
            alunni[nome_modifica] ["Ultima modifica"] = timestamp()

            with open ("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

        if info_modifica == "email":
            nuova_email = input("✌️ Inserisca la nuova email: ")
            alunni[nome_modifica]["Email"] = nuova_email
            alunni[nome_modifica] ["Ultima modifica"] = timestamp()

            with open ("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

# Azione d = Elimina alunno
    if azione == "d":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                        ELIMINA  ALUNNI                        ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        eliminare = input("🙅 Quale alunno desidera eliminare?\n"
                          "(Inserisca esclusivamente il numero matricola del alunno)\n")
        
# Salvo gli alunni eliminati in un file backup JSON
        with open ("alunni_eliminati_backup.json", "a") as filejson:
                alunno_eliminato = {eliminare: alunni[eliminare]}
                json.dump(alunno_eliminato, filejson, indent=4)

        del alunni[eliminare]

        with open ("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

        print(f"✅ Alunno {eliminare} eliminato correttamente!")
        
    if azione == "e":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                        ASSEGNA COMPITI                        ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        studente = input("🧑‍🏫 A che alunno desidera assegnare il compito?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n")
        
        descrizione = input("📑 Descrizione del compito:\n")

        task = genera_numero_task(compiti)
        
        alunni[studente] ["Compiti assegnati"] += 1

        compiti[task] = {"ID" : task,
                        "Descrizione": descrizione,
                        "Matricola" : studente,
                        "Stato" : "Assegnato",
                        "Data assegnazione" : timestamp(),
                        "Voto" : "Nessun voto inserito"}
        
# Aggiungo i compiti a un file JSON
        with open ("compiti.json", "w") as filejson:
            json.dump(compiti, filejson, indent=4)

        with open ("alunni.json", "w") as filejson:
            json.dump(alunni, filejson, indent=4)
        
        print(f"✅ {descrizione} assegnato con successo a {alunni[studente]["Nome"]} {alunni[studente]["Cognome"]}")

# Azione f = Registra voti      
    if azione == "f":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                     REGISTRA  VALUTAZIONE                     ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        studente = input("👩‍🏫 Di che studente vuole registrare il voto?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n")
        
# Controllo se 'studente' è all'interno del mio dizionario alunni       
        if studente not in alunni:
            print("❌ Matricola insistente, inserire un numero Matricola valido")
        else:
# Cerco se nel dizionario compiti c'è una chiave "Matricola" a cui corrisponde la mia strg studente
            cerca_studente = [compito for compito in compiti.values() if compito["Matricola"] == studente ]

# Se c'è una corrispondenza quindi cerca_studente = True
        if cerca_studente:
# Stampo ogni compito trovato
                for compito in cerca_studente:
                    print(f"{dizionario_senza_parentesi(compito)}")

                domanda = input ("📚 Di quale compito vuole registrare il voto?\n"
                            "Inserisca esclusivamente il numero task del compito\n")
                    
                print(dizionario_senza_parentesi(compiti[domanda]))

                nuovo_voto = input("📊 Inserisca la valutazione:\n")

# Salvo il nuovo voto nel dizionario e cambio lo stato da "assegnato" a "registrato"
# Con l'aggiunta del voto il compito diventa "completato" e quindi i compiti assegnati diminuiscono di 1
                compiti[domanda]["Voto"] = nuovo_voto
                compiti[domanda] ["Stato"] = "Registrato"
                alunni[studente] ["Compiti completati"] +=1
# I compiti però diminuiscono fino a 0, in modo da non avere -1 ecc
                alunni[studente] ["Compiti assegnati"] = max(0, alunni[studente].get("Compiti assegnati", 0) - 1)
# Salvo le modifiche nel file JSON
                with open ("compiti.json", "w") as filejson:
                    json.dump(compiti, filejson, indent=4)

                with open ("alunni.json", "w") as filejson:
                    json.dump(alunni, filejson, indent=4)
                
                print(f"✅ Valutazione inserita con successo!")

        else: 
            print("❌ Nessun compito trovato per questa Matricola!")

# Azione g = visualizza compiti
    if azione == "g":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                     VISUALIZZA COMPITI                        ║")
        print("╚═══════════════════════════════════════════════════════════════╝")
        
        studente = input("🙇‍♂️ Di che studente vuole visualizzare i compiti?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n")
        
        if studente not in alunni:
            print("❌ Matricola insistente, inserire un numero Matricola valido")

        else:
            cerca_studente = [compito for compito in compiti.values() if compito["Matricola"] == studente ]

            if cerca_studente:
                for compito in cerca_studente:
                    print(f"{dizionario_senza_parentesi(compito)}")
            else: 
                print("❌ Nessun compito trovato per questa Matricola!")

# Azione h = Visualizza statistiche
    if azione == "h":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                   VISUALIZZA STATISTICHE                      ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        studente = input("🙍‍♀️ Di che studente vuole visualizzare le statistiche?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n")
        
        if studente not in alunni:
            print("❌ Matricola insistente, inserire un numero Matricola valido")

        else:
# Gestione errore ZeroDivisionError
            try:
                media = media_voti(studente)
                print(f"📊 La media dei voti è: {media}")
            except ZeroDivisionError:
                print(f"⚠️ Nessun voto ancora registrato, impossibile calcolare la media")

            print(f"📖 Compiti assegnati: {alunni[studente]["Compiti assegnati"]}")
            print(f"📄 Compiti completati: {alunni[studente]["Compiti completati"]}")
# Gestione errore ValueError
            try:
                voto_max, voto_min = voto_max_min(studente)
                print(f"📈 Il voto massimo è: {voto_max}")
                print(f"📉 Il voto minimo è: {voto_min}")
            except ValueError:
                print(f"⚠️ Nessun voto ancora registrato, impossibile calcolare voto massimo e voto minimo")

            print(f"😮‍💨 Progressione voti nel tempo:\n")
            progressione = progressione_voti(studente)
# Azione i = ranking alunni per media voti
    if azione == "i":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                   RANKING PER MEDIA VOTI                      ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        ranking = []

        for matricola, dati in alunni.items():
            try:
                m = media_voti(matricola)
                ranking.append((matricola,m))
            except ZeroDivisionError:
                continue
        ranking.sort(key=lambda x: x[1], reverse=True)
        print("Posizione\tMatricola\tNome Cognome\t\tMedia")
        print("-" * 63)
        posizione = 1
        for matricola, m in ranking:
            nome = alunni[matricola]["Nome"]
            cognome = alunni[matricola]["Cognome"]
            print(f"    {posizione}\t\t{matricola}\t{nome} {cognome}\t\t{round(m, 2)}")
            posizione += 1

# Azione j = report compiti non completati
    if azione == "j":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                     COMPITI NON COMPLETATI                    ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        compiti_non_completati = [
            compito for compito in compiti.values()
            if compito["Stato"] == "Assegnato"]

        if not compiti_non_completati:
            print("✅ Tutti i compiti sono stati completati")

        else:
            for compito in compiti_non_completati:
                print(dizionario_senza_parentesi(compito))

# Azione k = salvataggio backup
    if azione == "k":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                       SALVATAGGIO BACKUP                      ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        domanda = input("🪄  Desideri fare il backup del file alunni, del file compiti o di entrambi?\n").lower()

        if "alunni" in domanda:

# Controllo se c'è una cartella nominata 'Salvataggi Backup', se non esiste la creo
            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")
                print ("📁 Cartella 'Salvataggi Backup' creata con successo")
                
# Creo il percorso dove andrò a inserire i salvataggi backup del file JSON
# Nel nome del file verrà aggiunta anche la data in cui viene salvato il file       
            percorso_backup_alunni = os.path.join("Salvataggi backup", f"alunni_backup_{timestamp()}.json")
            
            with open (percorso_backup_alunni, "w") as filejson:
                json.dump(alunni, filejson, indent=4)  

            print(f"🤗 'alunni_backup_{timestamp()}.json' salvato con successo dentro la cartella 'Salvataggi Backup'")

        if "compiti" in domanda:

            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")
                print ("📁 Cartella 'Salvataggi Backup' creata con successo")

            percorso_backup_compiti = os.path.join("Salvataggi Backup",f"compiti_backup_{timestamp()}.json" )       
            
            with open (percorso_backup_compiti, "w") as filejson:
                json.dump(compiti, filejson, indent=4)

            print(f"🤗 'compiti_backup_{timestamp()}.json' salvato con successo dentro la cartella 'Salvataggi Backup'")
        
        if "entrambi" in domanda or "tutti" in domanda:

            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")
                print ("📁 Cartella 'Salvataggi Backup' creata con successo")
            
            percorso_backup_alunni = os.path.join("Salvataggi backup", f"alunni_backup_{timestamp()}.json")

            with open (percorso_backup_alunni, "w") as filejson:
                json.dump(alunni, filejson, indent=4)

            percorso_backup_compiti = os.path.join("Salvataggi Backup",f"compiti_backup_{timestamp()}.json" )       

            with open (percorso_backup_compiti, "w") as filejson:
                json.dump(compiti, filejson, indent=4)
            
            print(f"🤗 'alunni_backup_{timestamp()}' e 'compiti_backup_{timestamp()}.json' salvati con successo dentro la cartella 'Salvataggi Backup'")

# Azione l = carica dati  
    if azione == "l":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                          CARICA  DATI                         ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

# Controllo se esiste la cartella da cui caricare i dati
        if not os.path.isdir("Salvataggi backup"):
            print("☹️ Non ci sono dati da caricare")
            continue
        
        if os.path.isdir("Salvataggi Backup"):
            print("📁 File trovati nella cartella:\n")

# Stampo i nomi dei file presenti nella cartella backup
            for file in os.listdir("Salvataggi Backup"):
                print(f"☝️ File trovato: {file}")

        domanda = input("📃 Di quale file desideri caricare i dati?\n")

        if domanda in os.listdir("Salvataggi Backup"):
            file_da_caricare = os.path.join("Salvataggi Backup", domanda)

            with open (file_da_caricare, "r") as filejson:
                dati_caricati = json.load(filejson)

# Se in 'domanda' è presente la dicitura 'alunni', carico il file e aggiorno il proprio dizionario
            if "alunni" in domanda.lower():
                with open ("alunni.json", "w") as filejson:
                    json.dump(dati_caricati, filejson, indent=4)
                print(f"✅ Dati_dati_caricati caricati correttamente da: {domanda}")

# Se in 'domanda' è presente la dicitura 'compiti', carico il file e aggiorno il proprio dizionario
            if "compiti" in domanda.lower():
                with open ("compiti.json", "w") as filejson:
                    json.dump(dati_caricati, filejson, indent=4)
                print(f"✅ Dati caricati correttamente da: {domanda}")

# Azione m = visualizza menù
    if azione == "m":
        continue
    
# Azione n = esci
    if azione == "n":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║                            ESCI                               ║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        domanda = input("🪄 Desidera salvare i dati prima di uscire?\n").lower()

        if domanda == "si":
            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")

            percorso_backup_alunni = os.path.join("Salvataggi backup", f"alunni_backup_{timestamp()}.json")

            with open (percorso_backup_alunni, "w") as filejson:
                    json.dump(alunni, filejson, indent=4)

            percorso_backup_compiti = os.path.join("Salvataggi Backup",f"compiti_backup_{timestamp()}.json" )       

            with open (percorso_backup_compiti, "w") as filejson:
                    json.dump(compiti, filejson, indent=4)
            
            print(f"✅ 'alunni_backup_{timestamp()}' e 'compiti_backup_{timestamp()}.json' salvati con successo dentro la cartella 'Salvataggi Backup'")
            print("👋 Grazie per aver usato il gestionale!")
            break

        if domanda == "no":
            print("👋 Grazie per aver usato il gestionale!")
            break







        
