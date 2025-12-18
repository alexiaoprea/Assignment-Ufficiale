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
            risultato += Fore.BLUE + f"{indent}{chiave}: " + Style.RESET_ALL +f"{valore}\n"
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
        if voto > 5:
            print(Fore.GREEN + f"{voto:4.1f}\t\t"f"{task}\t\t{data[:16]}"+ Style.RESET_ALL )
        else:
            print(Fore.RED + f"{voto:4.1f}\t\t"f"{task}\t\t{data[:16]}"+ Style.RESET_ALL)


    return 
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
#Controllo se esiste un file JSON con la lista degli alunni eliminati per farne il backup 
    percorso_archivio = os.path.join('Archivio', 'alunni_eliminati_backup.json')
    if os.path.exists(percorso_archivio) and os.path.getsize(percorso_archivio) > 0:
            with open (percorso_archivio, "r") as filejson:
                alunni_eliminati = json.load(filejson)

    else:
        alunni_eliminati= {}

# Menù iniziale
    print(
    "╔═══════════════════════════════════════════════════════════════╗\n"
    "║"+ Fore.LIGHTBLUE_EX +"          SISTEMA DI TRACCIAMENTO ALUNNI - ITS                 "+Style.RESET_ALL+"║\n"
    "╠═══════════════════════════════════════════════════════════════╣\n"
    "║"+Fore.BLUE+" a. Inserisci un nuovo alunno\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" b. Visualizza alunni registrati\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" c. Modifica dati alunno\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" d. Elimina alunno\t\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" e. Assegna compito a studente\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" f. Registra valutazione\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" g. Visualizza compiti di uno studente\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" h. Visualizza statistiche alunno\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" i. Ranking alunni per media voti\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" j. Report compiti non completati\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" k. Salva dati (backup)\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" l. Carica dati\t\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" m. Visualizza menù\t\t\t\t\t\t"+Style.RESET_ALL+"║\n" \
    "║"+Fore.BLUE+" n. Esci\t\t\t\t\t\t\t"+Style.RESET_ALL+"║\n"
    "╚═══════════════════════════════════════════════════════════════╝")

# Chiedo al utente che comando vuole eseguire
    azione = input(Fore.BLUE + "  🗿 Digiti un comando: "+ Style.RESET_ALL).lower()

    pulisci_schermo()

# Azione a = Inserisci alunno
    if azione == "a":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                    INSERISCI NUOVO ALUNNO                     "+Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        nome = input(Fore.BLUE + "✍️  Nome: " + Style.RESET_ALL)
        cognome = input(Fore.BLUE + "👉 Cognome: "+ Style.RESET_ALL)
        email = input(Fore.BLUE + "✌️  Email: " + Style.RESET_ALL)

# Metodo validazione email
        if not "@its.com" in email:
            print(Fore.RED + "❌ Email non valida, inserire '@its.com'"+ Style.RESET_ALL)
            continue

        matricola = genera_numero_matricola(alunni)
        print(Fore.BLUE + "📈 Matricola: "+ Style.RESET_ALL + f"{matricola}" )

        print(Fore.GREEN + f"✅ Alunno" + Style.RESET_ALL , f"'{nome} {cognome}'" + Fore.GREEN + " inserito con successo!"+ Style.RESET_ALL )
        print(Fore.BLUE + "📆 Data creazione: " + Style.RESET_ALL + f"{timestamp()}")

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
        print("║"+Fore.LIGHTBLUE_EX+"                       VISUALIZZA ALUNNI                       "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        domanda = input(Fore.BLUE + "🔎 Vuole visualizzare tutti gli alunni presenti nel registro o vuole visualizzarne uno in particolare?\n"
                        "Digiti 'Tutti' per visualizzarli tutti o inserisca il numero matricola di un singolo studente\n" + Style.RESET_ALL)
        
        if domanda == "Tutti" or domanda == "tutti":
            print(dizionario_senza_parentesi(alunni))

        if domanda in alunni:
            print(dizionario_senza_parentesi(alunni[domanda]))


# Azione c = Modifica alunni
    if azione == "c":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                        MODIFICA ALUNNI                        "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        print(dizionario_senza_parentesi(alunni))

        studente = input(Fore.BLUE + "👀 Che studente desidera modificare?\n" 
                              "(Inserisca esclusivamente il numero matricola del alunno)\n" + Style.RESET_ALL)
        print(dizionario_senza_parentesi(alunni[studente]))

        info_modifica = input(Fore.BLUE + "ℹ️ Quale informazione desidera modificare?\n"+ Style.RESET_ALL).lower()

        if info_modifica == "nome":
            nuovo_nome = input(Fore.BLUE + "✍️ Inserisca il nuovo nome: "+ Style.RESET_ALL)
            alunni[studente]["Nome"] = nuovo_nome
            alunni[studente] ["Ultima modifica"] = timestamp()
            print(Fore.GREEN + "✅ Nome modificato con successo" + Style.RESET_ALL)

            with open ("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

        if info_modifica == "cognome":
            nuovo_cognome = input(Fore.BLUE + "👉 Inserisca il nuovo cognome: "+ Style.RESET_ALL)
            alunni[studente]["Cognome"] = nuovo_cognome
            alunni[studente] ["Ultima modifica"] = timestamp()
            print(Fore.GREEN + "✅ Cognome modificato con successo" + Style.RESET_ALL)

            with open ("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

        if info_modifica == "email":
            nuova_email = input(Fore.BLUE + "✌️ Inserisca la nuova email: " + Style.RESET_ALL)
            alunni[studente]["Email"] = nuova_email
            alunni[studente] ["Ultima modifica"] = timestamp()
            print(Fore.GREEN + "✅ Email modificato con successo" + Style.RESET_ALL)

            with open("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

# Azione d = Elimina alunno
    if azione == "d":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                        ELIMINA  ALUNNI                        "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        studente = input(Fore.BLUE + "🙅 Quale alunno desidera eliminare?\n"
                          "(Inserisca esclusivamente il numero matricola del alunno)\n"+ Style.RESET_ALL)
        
        alunni_eliminati[studente] = alunni[studente]

        if not os.path.isdir("Archivio"):
            os.makedirs("Archivio")
            
        percorso_alunni_eliminati = os.path.join("Archivio", "alunni_eliminati_backup.json")
            
# Salvo gli alunni eliminati in un file backup JSON
        with open (percorso_alunni_eliminati, "w") as filejson:
            json.dump(alunni_eliminati, filejson, indent=4)

        del alunni[studente]

        with open ("alunni.json", "w") as filejson:
                json.dump(alunni, filejson, indent=4)

        print(Fore.GREEN + f"✅ Alunno" + Style.RESET_ALL, f"{studente}" + Fore.GREEN+ " eliminato correttamente!" + Style.RESET_ALL)
        
    if azione == "e":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                        ASSEGNA COMPITI                        "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        studente = input(Fore.BLUE + "🧑 A che alunno desidera assegnare il compito?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n" + Style.RESET_ALL)
        
        descrizione = input(Fore.BLUE + "📑 Descrizione del compito:\n"+ Style.RESET_ALL)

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
        
        print(Fore.GREEN +f"✅ {descrizione}"" assegnato con successo a " f"{alunni[studente]["Nome"]} {alunni[studente]["Cognome"]}" + Style.RESET_ALL)

# Azione f = Registra voti      
    if azione == "f":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                     REGISTRA  VALUTAZIONE                     "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        studente = input(Fore.BLUE + "👩 Di che studente vuole registrare il voto?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n"+ Style.RESET_ALL)
        
# Controllo se 'studente' è all'interno del mio dizionario alunni       
        if studente not in alunni:
            print(Fore.RED + "❌ Matricola insistente, inserire un numero Matricola valido"+ Style.RESET_ALL)
        else:
# Cerco se nel dizionario compiti c'è una chiave "Matricola" a cui corrisponde la mia strg studente
            cerca_studente = [compito for compito in compiti.values() if compito["Matricola"] == studente ]

# Se c'è una corrispondenza quindi cerca_studente = True
            if cerca_studente:
# Stampo ogni compito trovato
                for compito in cerca_studente:
                    print(f"{dizionario_senza_parentesi(compito)}")

                domanda = input (Fore.BLUE + "📚 Di quale compito vuole registrare il voto?\n"
                            "Inserisca esclusivamente il numero task del compito\n"+ Style.RESET_ALL)
                    
                print(dizionario_senza_parentesi(compiti[domanda]))

                nuovo_voto = input(Fore.BLUE + "📊 Inserisca la valutazione:\n" + Style.RESET_ALL)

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
                
                print(Fore.GREEN + f"✅ Valutazione inserita con successo!"+ Style.RESET_ALL)

            else: 
                print(Fore.RED + "❌ Nessun compito trovato per questa Matricola!"+ Style.RESET_ALL)

# Azione g = visualizza compiti
    if azione == "g":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                      VISUALIZZA  COMPITI                      "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")
        
        studente = input(Fore.BLUE + "🙇 Di che studente vuole visualizzare i compiti?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n"+ Style.RESET_ALL)
        
        if studente not in alunni:
            print(Fore.RED + "❌ Matricola insistente, inserire un numero Matricola valido" + Style.RESET_ALL)

        else:
            cerca_studente = [compito for compito in compiti.values() if compito["Matricola"] == studente ]

            if cerca_studente:
                for compito in cerca_studente:
                    print(f"{dizionario_senza_parentesi(compito)}")
            else: 
                print(Fore.RED + "❌ Nessun compito trovato per questa Matricola!" + Style.RESET_ALL)

# Azione h = Visualizza statistiche
    if azione == "h":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                    VISUALIZZA  STATISTICHE                    "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        studente = input(Fore.BLUE + "🙍 Di che studente vuole visualizzare le statistiche?\n"
                         "(Inserisca esclusivamente il numero matricola del alunno)\n" + Style.RESET_ALL)
        
        if studente not in alunni:
            print(Fore.RED + "❌ Matricola insistente, inserire un numero Matricola valido" + Style.RESET_ALL)

        else:
# Gestione errore ZeroDivisionError
            try:
                media = media_voti(studente)
                print(Fore.BLUE + "\n📊 La media dei voti è: " + Style.RESET_ALL + f"{media}")
            except ZeroDivisionError:
                print(Fore.YELLOW + "⚠️ Nessun voto ancora registrato, impossibile calcolare la media" + Style.RESET_ALL)

            print(Fore.BLUE + "📖 Compiti assegnati: "+ Style.RESET_ALL + f"{alunni[studente]["Compiti assegnati"]}")
            print(Fore.BLUE + "📄 Compiti completati: " + Style.RESET_ALL + f"{alunni[studente]["Compiti completati"]}")
# Gestione errore ValueError
            try:
                voto_max, voto_min = voto_max_min(studente)
                print(Fore.BLUE + "📈 Il voto massimo è: " + Style.RESET_ALL + f"{voto_max}")
                print(Fore.BLUE + "📉 Il voto minimo è: " + Style.RESET_ALL +f"{voto_min}")
            except ValueError:
                print(Fore.YELLOW + "⚠️ Nessun voto ancora registrato, impossibile calcolare voto massimo e voto minimo"+ Style.RESET_ALL)

            print(Fore.BLUE + "\n💨 Progressione voti nel tempo:\n"+ Style.RESET_ALL)
            progressione = progressione_voti(studente)

# Azione i = ranking alunni per media voti
    if azione == "i":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                    RANKING PER  MEDIA VOTI                    "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        ranking = []

        for matricola, dati in alunni.items():
            try:
                m = media_voti(matricola)
                ranking.append((matricola,m))
            except ZeroDivisionError:
                continue
        ranking.sort(key=lambda x: x[1], reverse=True)
        print(Fore.MAGENTA + "Posizione\tMatricola\tNome Cognome\t\tMedia" + Style.RESET_ALL)
        print("-" * 63)
        posizione = 1
        for matricola, m in ranking:
            nome = alunni[matricola]["Nome"]
            cognome = alunni[matricola]["Cognome"]
            if posizione == 1:
                print(f"   🥇{posizione}\t\t{matricola}\t{nome} {cognome}\t\t{round(m, 2)}")
                posizione += 1
            elif posizione == 2:
                print(f"   🥈{posizione}\t\t{matricola}\t{nome} {cognome}\t\t{round(m, 2)}")
                posizione += 1
            elif posizione == 3:
                print(f"   🥉{posizione}\t\t{matricola}\t{nome} {cognome}\t\t{round(m, 2)}")
                posizione += 1
            else:
                print(f"     {posizione}\t\t{matricola}\t{nome} {cognome}\t\t{round(m, 2)}")
                posizione += 1

# Azione j = report compiti non completati
    if azione == "j":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                     COMPITI NON COMPLETATI                    "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        compiti_non_completati = [
            compito for compito in compiti.values()
            if compito["Stato"] == "Assegnato"]

        if not compiti_non_completati:
            print(Fore.GREEN + "✅ Tutti i compiti sono stati completati"+ Style.RESET_ALL)

        else:
            for compito in compiti_non_completati:
                print(dizionario_senza_parentesi(compito))

# Azione k = salvataggio backup
    if azione == "k":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                      SALVATAGGIO  BACKUP                      "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        domanda = input(Fore.BLUE + "🪄  Desideri fare il backup del file alunni, del file compiti o di entrambi?\n"+ Style.RESET_ALL).lower()

        if "alunni" in domanda:

# Controllo se c'è una cartella nominata 'Salvataggi Backup', se non esiste la creo
            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")
                print (Fore.GREEN + "📁 Cartella 'Salvataggi Backup' creata con successo"+ Style.RESET_ALL)
                
# Creo il percorso dove andrò a inserire i salvataggi backup del file JSON
# Nel nome del file verrà aggiunta anche la data in cui viene salvato il file       
            percorso_backup_alunni = os.path.join("Salvataggi backup", f"alunni_backup_{timestamp()}.json")
            
            with open (percorso_backup_alunni, "w") as filejson:
                json.dump(alunni, filejson, indent=4)  

            print(Fore.GREEN + f"🤗 'alunni_backup_{timestamp()}.json' salvato con successo dentro la cartella 'Salvataggi Backup'" + Style.RESET_ALL)

        if "compiti" in domanda:

            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")
                print (Fore.GREEN + "📁 Cartella 'Salvataggi Backup' creata con successo"+ Style.RESET_ALL)

            percorso_backup_compiti = os.path.join("Salvataggi Backup",f"compiti_backup_{timestamp()}.json" )       
            
            with open (percorso_backup_compiti, "w") as filejson:
                json.dump(compiti, filejson, indent=4)

            print(Fore.GREEN +  f"🤗 'compiti_backup_{timestamp()}.json'salvato con successo dentro la cartella 'Salvataggi Backup'"+ Style.RESET_ALL)
        
        if "entrambi" in domanda or "tutti" in domanda:

            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")
                print (Fore.GREEN + "📁 Cartella 'Salvataggi Backup' creata con successo"+ Style.RESET_ALL)
            
            percorso_backup_alunni = os.path.join("Salvataggi backup", f"alunni_backup_{timestamp()}.json")

            with open (percorso_backup_alunni, "w") as filejson:
                json.dump(alunni, filejson, indent=4)

            percorso_backup_compiti = os.path.join("Salvataggi Backup",f"compiti_backup_{timestamp()}.json" )       

            with open (percorso_backup_compiti, "w") as filejson:
                json.dump(compiti, filejson, indent=4)
            
            print(Fore.GREEN + f"🤗 'alunni_backup_{timestamp()}' e 'compiti_backup_{timestamp()}.json' salvati con successo dentro la cartella 'Salvataggi Backup'" + Style.RESET_ALL)

# Azione l = carica dati  
    if azione == "l":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                          CARICA DATI                          "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

# Controllo se esiste la cartella da cui caricare i dati
        if not os.path.isdir("Salvataggi backup"):
            print(Fore.YELLOW + "☹️ Non ci sono dati da caricare"+ Style.RESET_ALL)
            continue
        
        if os.path.isdir("Salvataggi Backup"):
            print(Fore.BLUE + "📁 File trovati nella cartella:\n"+ Style.RESET_ALL)

# Stampo i nomi dei file presenti nella cartella backup
            for file in os.listdir("Salvataggi Backup"):
                print(Fore.GREEN + "☝️ File trovato: " + Style.RESET_ALL +f"{file}")

        domanda = input(Fore.BLUE + "📃 Di quale file desideri caricare i dati?\n"+ Style.RESET_ALL)

        if domanda in os.listdir("Salvataggi Backup"):
            file_da_caricare = os.path.join("Salvataggi Backup", domanda)

            with open (file_da_caricare, "r") as filejson:
                dati_caricati = json.load(filejson)

# Se in 'domanda' è presente la dicitura 'alunni', carico il file e aggiorno il proprio dizionario
            if "alunni" in domanda.lower():
                with open ("alunni.json", "w") as filejson:
                    json.dump(dati_caricati, filejson, indent=4)
                print(Fore.GREEN + "✅ Dati_dati_caricati caricati correttamente da: "+ Style.RESET_ALL + f"{domanda}")

# Se in 'domanda' è presente la dicitura 'compiti', carico il file e aggiorno il proprio dizionario
            if "compiti" in domanda.lower():
                with open ("compiti.json", "w") as filejson:
                    json.dump(dati_caricati, filejson, indent=4)
                print(Fore.GREEN +"✅ Dati caricati correttamente da: "+ Style.RESET_ALL+ f"{domanda}")

# Azione m = visualizza menù
    if azione == "m":
        continue
    
# Azione n = esci
    if azione == "n":
        print("╔═══════════════════════════════════════════════════════════════╗")
        print("║"+Fore.LIGHTBLUE_EX+"                             ESCI                              "+ Style.RESET_ALL+"║")
        print("╚═══════════════════════════════════════════════════════════════╝")

        domanda = input(Fore.BLUE +"🪄 Desidera salvare i dati prima di uscire?\n"+ Style.RESET_ALL).lower()

        if domanda == "si":
            if not os.path.isdir("Salvataggi backup"):
                os.makedirs("Salvataggi Backup")

            percorso_backup_alunni = os.path.join("Salvataggi backup", f"alunni_backup_{timestamp()}.json")

            with open (percorso_backup_alunni, "w") as filejson:
                    json.dump(alunni, filejson, indent=4)

            percorso_backup_compiti = os.path.join("Salvataggi Backup",f"compiti_backup_{timestamp()}.json" )       

            with open (percorso_backup_compiti, "w") as filejson:
                    json.dump(compiti, filejson, indent=4)
            
            print(Fore.GREEN + f"✅'alunni_backup_{timestamp()}' e 'compiti_backup_{timestamp()}.json' salvati con successo dentro la cartella 'Salvataggi Backup'"+ Style.RESET_ALL)
            print(Fore.BLUE + "👋 Grazie per aver usato il gestionale!"+ Style.RESET_ALL)
            break

        if domanda == "no":
            print(Fore.BLUE + "👋 Grazie per aver usato il gestionale!"+ Style.RESET_ALL)
            break







        
