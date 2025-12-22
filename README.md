# Sistema di Tracciamento Alunni (Alexia Oprea)
Il seguente programma è un semplice gestionale di alunni, che permette di aggiungere, modificare e eliminare alunni, gestire i compiti assegnati e calcolare il ranking in base alla media voti, salvando i dati in dei file JSON.
Èutilizzabile interamente via terminale.

## Requisisti e installazione

- Python 3.14

- Libreria Colorama (pip install colorama)

## Istruzioni per l'installazione
~~~
git clone https://github.com/alexiaoprea/Assignment-Ufficiale.git

cd tua-cartella

pip install Colorama

python sistema_alunni_ITS.py 
~~~
## Features
- Inserimento alunno (come,cognome,email) con generazione automatica del numero matricola (es. MAT2025001).

- Salvataggio e caricamento dati da file 'dati_alunni.json', 'dati_compiti.json' e 'dati_alunni_eliminati.json'(quando presente).

- Calcolo della media voti e ranking degli studenti in ordine decrescente.

- Visualizzazione dei compiti non completati in base allo stato (es. "Assegnato").

- Interfaccia testuale colorata tramite la lobreria Colorama.

- In ogni input del programma, premendo il tasto 'm', tornerà al menù principale

- Alla creazione di un nuovo alunno, nella sezione email, la mail dovrà sempre finire in '@its.com', sennò da errore

- Quando viene eliminato un alunno, viene creata una cartella 'Archivio' dove vengono salvati tutti gli alunni eliminati

- Quando viene fatto un backup, viene creata una cartella 'Backup'

## Esempio di esecuzione
╔═══════════════════════════════════════════════════════════════╗
║          SISTEMA DI TRACCIAMENTO ALUNNI - ITS                 ║
╠═══════════════════════════════════════════════════════════════╣
║ a. Inserisci un nuovo alunno                                  ║
║ b. Visualizza alunni registrati                               ║
║ c. Modifica dati alunno                                       ║
║ d. Elimina alunno                                             ║
║ e. Assegna compito a studente                                 ║
║ f. Registra valutazione                                       ║
║ g. Visualizza compiti di uno studente                         ║
║ h. Visualizza statistiche alunno                              ║
║ i. Ranking alunni per media voti                              ║
║ j. Report compiti non completati                              ║
║ k. Salva dati (backup)                                        ║
║ l. Carica dati                                                ║
║ m. Visualizza menù                                            ║
║ n. Esci                                                       ║
╚═══════════════════════════════════════════════════════════════╝
  🗿 Digiti un comando: a

╔═══════════════════════════════════════════════════════════════╗
║                    INSERISCI NUOVO ALUNNO                     ║
╚═══════════════════════════════════════════════════════════════╝
✍️  Nome: Luigi

╔═══════════════════════════════════════════════════════════════╗
║                    INSERISCI NUOVO ALUNNO                     ║
╚═══════════════════════════════════════════════════════════════╝
✍️  Nome: Luigi
👉 Cognome: Verdi

╔═══════════════════════════════════════════════════════════════╗
║                    INSERISCI NUOVO ALUNNO                     ║
╚═══════════════════════════════════════════════════════════════╝
✍️  Nome: Luigi
👉  Cognome: Verdi
✌️  Email: luigi.verdi@its.com

╔═══════════════════════════════════════════════════════════════╗
║                    INSERISCI NUOVO ALUNNO                     ║
╚═══════════════════════════════════════════════════════════════╝
✍️  Nome: Luigi
👉  Cognome: Verdi
✌️  Email: luigi.verdi@its.com
📈  Matricola: MAT2025007
✅  Alunno 'Luigi Verdi' inserito con successo!
📆  Data creazione: 22-12-2025 15:31:52