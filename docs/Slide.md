# UFS 03 · Lezione 01

Trascrizione delle 34 slide per la classe. Le tabelle seguono l’ordine delle slide e i comandi si possono copiare. [Apri le slide in PDF](Slide.pdf).

## 01 · DevOps, IoT e Digital Thread

Keneth Arias

## 02 · Durata e contenuti

48 ore in 12 lezioni

- 4 ore di fondamenti IT e software
- 40 ore di progetto sul motore M01
- 4 ore di collaudo e prova individuale

Argomenti

- Requisiti, Git e DevOps
- IoT, telemetria e MQTT
- Docker e integrazione continua
- Digital Twin e Digital Thread
- Modelli predittivi, cloud e rilascio

## 03 · Obiettivi delle 48 ore

- Avviare un servizio e capire perché una richiesta fallisce.
- Correggere un errore e dimostrare la modifica con un test.
- Ricostruire lo stato di M01 anche se arrivano messaggi fuori ordine.
- Confrontare una previsione con la temperatura misurata.
- Risalire da un ordine di manutenzione alla decisione e ai dati di partenza.

## 04 · Valutazione finale

- La proposta di valutazione assegna 60 punti al progetto e 40 alla prova individuale.
- In gruppi di 3 o 4, consegnerete il programma e le istruzioni per ripetere il collaudo.
- Un altro gruppo proverà la vostra versione su una postazione diversa.
- Ognuno spiegherà una propria modifica e mostrerà il test che la verifica.
- La prima esercitazione è senza voto.

## 05 · Da dove cominciamo?

- Estrai UFS03-Aula-Laptop.zip in una cartella in cui puoi salvare i file.
- Apri Inizia-qui.pdf. La seconda pagina è la scheda di riserva.
- Resta nella cartella di Aula.html per il simulatore e il sensore del portatile.
- Alla slide 18 entra in M01. Se vedi già avvio.py, sei nella cartella giusta.
- Segui M01/Lezione-01.pdf e salva una copia personale di primo-turno.md.

## 06 · Fondamenti IT e sviluppo software

Keneth Arias

Oggi avvierai un servizio, correggerai un confronto e spiegherai se puoi usare la misura di M01.

## 07 · Ti fideresti di questo display?

*Motore M01 alle 10:00 UTC. Il display segna 68 °C al 94% di carico. Ora della misura nascosta.*

Il turno di M01

Alle 10:00 UTC il display segna 68 °C. Il motore lavora al 94% di carico. Il lotto L17 finisce tra cinque minuti.

Prima di chiamare la manutenzione, quale informazione chiederesti?

## 08 · Apri il terminale nella cartella giusta

Apri la cartella che contiene Aula.html. Nella barra degli indirizzi di Esplora file scrivi powershell e premi Invio.

```powershell
Get-Location
```

Mostra il percorso della cartella in cui ti trovi.

```powershell
Get-ChildItem
```

Elenca le cartelle e i file che puoi aprire da qui.

Vedi Prepara-Aula.ps1, sensore_pc.py e la cartella M01?

## 09 · Quali programmi ci sono già?

Controlla la postazione

```powershell
.\Prepara-Aula.ps1
```

Servono Python 3.11 o successivo, un editor e il browser. Se il controllo propone py -3, usalo al posto di python in tutti i comandi.

Installa i programmi mancanti solo con il permesso del docente

```powershell
.\Prepara-Aula.ps1 -Installa
```

Riapri PowerShell e ripeti il controllo. Git servirà dalla lezione 3.

## 10 · Mentre si completa la configurazione

Se il controllo va a buon fine

- Apri Aula.html e scegli Motore M01.
- Esprimi il tuo voto senza aprire il registro.
- Cerca il file sensore_pc.py e aprilo nell’editor.

Se un passaggio si blocca

- Annota il comando e l’errore.
- Avvisa il docente. Se serve, usa Inizia-qui.pdf a p. 2 con un compagno, coprendo la tabella durante il voto.
- Appena puoi, ripeti tu la prova al PC.

## 11 · Che cosa succede quando apri l’editor?

| Componente | Che cosa fa durante l’avvio |
| --- | --- |
| Disco | Conserva il programma e i file salvati. |
| Sistema operativo | Avvia il processo e gli assegna le risorse. |
| RAM | Tiene a disposizione il codice e i dati in uso. |
| CPU | Esegue le istruzioni del programma. |

Se chiudi l’editor, che cosa rimane sul disco?

## 12 · Il file e il processo

Prima di avviare Python

sensore_pc.py è un file sul disco. Puoi leggerne le istruzioni nell’editor anche quando il programma è fermo.

Durante l’esecuzione

Python esegue le istruzioni in un processo. Windows gli assegna un numero identificativo, il PID.

Se esegui lo stesso file due volte, quanti processi possono partire?

## 13 · Il portatile diventa un sensore

Nella cartella di Aula.html sostituisci PC07 con il codice del banco. Prima di iniziare chiudi l’editor.

```powershell
python sensore_pc.py --id PC07
```

- Il sensore registra 15 campioni di CPU e RAM, circa uno al secondo.
- Dopo 5 secondi apri l’editor. Annota il numero del campione o l’ora UTC.
- Alla fine cerca il nuovo file JSONL nella cartella misure.

## 14 · Come si legge la registrazione?

*In Aula.html, scheda Portatile, il comando Scegli il file JSONL apre una registrazione locale.*

Apri Aula.html e scegli Portatile

Premi “Scegli il file JSONL”. Apri la registrazione in misure e annota il picco CPU e il campione prima di caricare un altro file.

Ripeti sullo stesso PC senza aprire l’editor. Confronta i due picchi, anche se sono simili.

## 15 · Quando ha lavorato di più la CPU?

*Quindici campioni di PC07. La RAM resta al 27%. La CPU parte al 5,1% e raggiunge un massimo dell’11% al campione 11.*

15 campioni di PC07

L’asse orizzontale indica il campione. In quale punto la CPU raggiunge il massimo?

Il picco basta per dire quale programma lo ha causato?

## 16 · Dentro una riga JSONL

Il file JSONL contiene un evento per riga. Solo qui il testo va a capo.

```json
{"asset_id":"PC07", "event_id":"4daef6413e2d-001", "ts":"2026-12-08T18:31:45.376Z", "cpu_pct":5.1, "ram_pct":27}
```

asset_id identifica il portatile. event_id distingue i campioni. Il campo ts registra l’istante di misura. La Z finale indica l’ora UTC.

Quali campi cambiano a ogni misura? Quali valori possono ripetersi?

## 17 · Dove cercheresti il problema?

| File nella cartella M01 | Che cosa contiene | Quando aprirlo |
| --- | --- | --- |
| avvio.py | Codice Python | Per capire che cosa legge il programma. |
| config.json | Porta e ID del motore | Per sapere dove si collega il browser. |
| dati/eventi.jsonl | Misure del motore | Per controllare un valore ricevuto. |
| dati/turno.log | Registro del turno | Per ricostruire un’anomalia. |

Il codice dice come fare, la configurazione dice dove, i dati sono le misure e il log racconta gli eventi. Dove cambi la porta?

## 18 · Il primo programma Python

```powershell
cd M01
```

Salta questo passaggio se vedi già avvio.py.

```powershell
python --version
```

Controlla che la versione sia almeno 3.11.

```powershell
python avvio.py
```

Osserva la misura di esempio.

Dopo il messaggio puoi già scrivere un nuovo comando. Perché?

## 19 · Un servizio resta in ascolto

Avvia il servizio una sola volta da M01. Lascia aperto il terminale.

```powershell
python servizio.py
```

- Annota il PID nel terminale e cercalo in Gestione attività (Ctrl+Shift+Esc → Dettagli).
- Il servizio attende le richieste del browser, che in questa prova è il client.
- Apri nel browser l’indirizzo che il programma ha stampato.

## 20 · Come si legge un indirizzo web?

`http://127.0.0.1:8765/health`

| Parte | Che cosa indica nella prova |
| --- | --- |
| http | Il protocollo con cui il browser invia la richiesta. |
| 127.0.0.1 | Il portatile su cui hai aperto il browser. |
| 8765 | La porta su cui il servizio attende le richieste. |
| /health | Il percorso per chiedere se il servizio è attivo. |

*Schema locale: Browser (client) — `GET /health` su `127.0.0.1:8765` → `servizio.py` (processo, PID attivo) ← legge all’avvio — `config.json` (porta 8765, su disco).*

## 21 · Che cosa cambia se manca una lettera?

Prima richiesta

`http://127.0.0.1:8765/health`

Seconda richiesta, senza la lettera «l» di health

`http://127.0.0.1:8765/heath`

Leggi il codice accanto a GET /health o GET /heath. Ignora le righe per /favicon.ico.

## 22 · Che cosa cambia se fermi il servizio?

Torna nel terminale in cui hai avviato il servizio. Premi Ctrl+C e ricarica nel browser la pagina /health.

Nel browser

Che cosa compare al posto della risposta che avevi ottenuto prima?

Nel terminale

Compare un nuovo codice HTTP? In Gestione attività il PID di python.exe scompare, mentre servizio.py resta sul disco.

## 23 · Il servizio ha risposto?

| Prova | Risultato | Prima verifica |
| --- | --- | --- |
| /health con servizio attivo | HTTP 200 | Leggi il contenuto della risposta. |
| /heath con servizio attivo | HTTP 404 | Controlla come hai scritto il percorso. |
| /health dopo Ctrl+C | Nessuna risposta HTTP | Controlla il processo e la porta. |

Servizio attivo (HTTP 200) ≠ dato fresco: il codice 200 dimostra che la temperatura di M01 è recente?

## 24 · Una regola da tradurre in codice

Al banco proviamo ritardi non negativi. Accettiamo fino a 60 secondi inclusi. Definiremo la regola del motore M01 nella prossima lezione.

| Ritardo | Lo accetti? | Quale parte della regola usi? |
| --- | --- | --- |
| 59 secondi | Sì oppure no? | Scrivi il motivo. |
| 60 secondi | Sì oppure no? | Scrivi il motivo. |
| 61 secondi | Sì oppure no? | Scrivi il motivo. |

Compila “Atteso” a p. 2 di Lezione-01.pdf prima di aprire banco.py.

## 25 · Come funziona entro_limite?

```python
def entro_limite(secondi, limite):
    return secondi < limite
```

- def introduce la funzione. I parametri sono secondi e limite.
- Il confronto < verifica se il primo numero è minore del secondo.
- return restituisce True oppure False a chi ha chiamato la funzione.

Che cosa restituisce entro_limite(60, 60)?

## 26 · Quale test fallisce?

Compila “Prima” per i tre ritardi

```powershell
python banco.py
```

Verifica anche che la funzione usi il parametro limite

```powershell
python -m unittest -v test_banco test_limite
```

Cerca FAIL: il rosso iniziale dimostra che il test rileva il difetto. Quale caso fallisce?

## 27 · Correggi una sola condizione

Cambia un solo operatore nella riga con return di banco.py. Salva il file, lascia invariati i due file di test e ripeti i comandi.

```powershell
python banco.py
```

```powershell
python -m unittest -v test_banco test_limite
```

Compila “Dopo”. Spiega che cosa cambia e prevedi gli esiti per 31 s su 30 e 90 s su 120.

## 28 · Che cosa dimostra la seconda prova?

| Ritardo | Atteso | Prima della modifica | Dopo la modifica |
| --- | --- | --- | --- |
| 59 s | … | … | … |
| 60 s | … | … | … |
| 61 s | … | … | … |

Confronta le tre colonne con un compagno.

Da rosso a verde: come dimostri che la funzione rispetta anche limiti diversi da 60 secondi?

## 29 · Quale misura resta sul display?

| Ordine di arrivo | ID evento | Ora della misura (UTC) | Temperatura |
| --- | --- | --- | --- |
| 1 | E01 | 09:55 | 66,5 °C |
| 2 | E02 | 09:56 | 68 °C |
| 3 | E02 | 09:56 | 68 °C |
| 4 | E03 | 09:54 | 52 °C |
| 5 | E04 | 09:58 | Mancante |

Alle 10:00 UTC, quale misura completa è la più recente? Calcola a mano il tempo trascorso sui primi cinque arrivi, prima di aprire il registro.

## 30 · Due letture a 68 °C

*Alle 10:00 UTC, E02 delle 09:56 indica 68 °C e risale a 240 secondi fa.*

*Alle 10:01 UTC, E05 indica 68 °C ed è appena arrivata (0 secondi).*

E02 delle 09:56: alle 10:00 sono trascorsi 240 s.

E05 arriva alle 10:01: tempo trascorso 0 s.

## 31 · Riparti da un nuovo terminale

Riapri il terminale in M01. Lavora senza appunti. Il compagno osserva la sequenza, poi vi scambiate i ruoli.

Verifica il tempo trascorso che hai calcolato alle 10:00.

Riavvia il servizio, controlla /health e fermalo.

Quale programma ti ha mostrato il tempo trascorso dalla misura? Che cosa hai verificato con il browser?

## 32 · Che cosa succede dopo 120 secondi?

E05 registra 68 °C alle 10:01:00 UTC. Per la freschezza di M01 ipotizziamo un tempo trascorso da 0 a 120 secondi inclusi. Il limite di 60 secondi vale solo per il banco.

| Ora del controllo | Tempo trascorso da E05 | Useresti la misura? |
| --- | --- | --- |
| 10:03:00 | 120 secondi | Motiva la scelta. |
| 10:03:01 | 121 secondi | Motiva la scelta. |

Come formuleresti il requisito per evitare ambiguità?

## 33 · Dove vanno le misure del portatile?

Oggi · File locale e HTTP

`sensore_pc.py` salva i campioni sul disco in `misure/*.jsonl`. Con `servizio.py` il browser invia una richiesta e attende una risposta (modello client–server HTTP).

Dalla lezione 4 · Broker MQTT

Un sensore pubblica ogni nuova misura su un topic di un broker MQTT (modello publish–subscribe), senza attendere una richiesta del browser.

Quando conviene attendere una richiesta (HTTP) e quando conviene pubblicare ogni nuova misura appena arriva (MQTT)?

## 34 · Il mio primo turno

Consegna solo la copia personale di primo-turno.md, salvata fuori dalla cartella estratta (o del gruppo). Compila tutte e sette le voci.

- Da quale cartella sei partito? Che differenza c’è fra file e processo?
- Indica PID, porta, le due risposte e che cosa è successo dopo Ctrl+C.
- Quale test falliva? Spiega la modifica e mostra le prove prima e dopo.
- Riporta i due picchi CPU e il tempo trascorso dalla misura di M01 alle 10:00 UTC.

Quale domanda porterai al capoturno? Prima di uscire ferma il servizio.
