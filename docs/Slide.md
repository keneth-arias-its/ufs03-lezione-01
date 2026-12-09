# UFS 03 · Lezione 01

Trascrizione delle 34 slide per la classe. Le tabelle seguono l’ordine delle slide e i comandi si possono copiare. [Apri le slide in PDF](Slide.pdf).

## 01 · DevOps, IoT e Digital Thread

Keneth Arias

## 02 · Durata e contenuti

48 ore in 12 lezioni

- 4 ore di fondamenti IT, Edge e Cloud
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

## 06 · Fondamenti IT, Edge e Cloud

Keneth Arias

Oggi trasformi il portatile in un nodo Edge, configuri un servizio locale, correggi due confini in Python e progetti la mappa OT · Edge · Cloud.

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

## 11 · Dentro un nodo: file, processo e risorse

| Componente | Che cosa fa durante l’avvio |
| --- | --- |
| Disco | Conserva il programma e i file salvati. |
| Sistema operativo | Avvia il processo e gli assegna le risorse. |
| RAM | Tiene a disposizione il codice e i dati in uso. |
| CPU | Esegue le istruzioni del programma. |

Ripasso rapido: ogni processo attivo riceve un PID. Se chiudi il programma, che cosa resta sul disco?

## 12 · Tre livelli: Campo (OT) · Edge · Cloud

| Livello | Tempi e vincoli | Ruolo sul sistema M01 |
| --- | --- | --- |
| Campo (OT) | Millisecondi · sicurezza | Sensori e protezioni a bordo macchina, mai su internet. |
| Edge (fabbrica) | Secondi · opera offline | Filtra misure, salva buffer locale (JSONL) e decide sul turno. |
| Cloud (remoto) | Minuti/ore · elastico | Aggrega più fabbriche, storico lungo e addestramento ML. |

In quale livello opera oggi il tuo portatile con `sensore_pc.py` e `servizio.py`?

## 13 · Il portatile diventa un nodo Edge

Nella cartella di Aula.html sostituisci PC07 con il codice del banco. Prima di iniziare chiudi l’editor.

```powershell
python sensore_pc.py --id PC07
```

- Il sensore registra 15 campioni di CPU e RAM, circa uno al secondo.
- Dopo 5 secondi apri l’editor. Annota il numero del campione o l’ora UTC.
- Il file JSONL in `misure` funge da buffer locale (*store-and-forward*) anche senza rete.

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

`asset_id` identifica il nodo Edge, `event_id` distingue i campioni e `ts` usa UTC (`Z`) per evitare ambiguità tra stabilimento e Cloud.

Quali campi cambiano a ogni misura? Quali valori possono ripetersi?

## 17 · Codice, configurazione, buffer e log

| File nella cartella M01 | Che cosa contiene | Quando aprirlo |
| --- | --- | --- |
| servizio.py / avvio.py | Codice Python | Logica applicativa (invariata fra gli ambienti). |
| config.json | Porta e ID del motore | Configurazione esterna (12-Factor): cambia per ambiente. |
| dati/eventi.jsonl | Misure del motore | Buffer locale delle misure (JSONL). |
| dati/turno.log | Registro del turno | Flusso eventi del turno (INFO / WARN / ERROR). |

Separazione 12-Factor: perché porta e ID stazione stanno in `config.json` e non scritti nel codice Python?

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

## 19 · Un microservizio Edge in ascolto

Avvia il servizio una sola volta da M01. Lascia aperto il terminale.

```powershell
python servizio.py
```

- Annota il PID e cercalo in Gestione attività (Ctrl+Shift+Esc → Dettagli). Prova ad avviare una seconda istanza: viene bloccata.
- Il servizio attende le richieste del browser, che in questa prova è il client.
- Apri nel browser `/health` (liveness probe) e `/info` (configurazione esposta).

## 20 · Come si legge un indirizzo web?

`http://127.0.0.1:8765/health`

| Parte | Che cosa indica nella prova |
| --- | --- |
| http | Il protocollo con cui il browser invia la richiesta. |
| 127.0.0.1 | Loopback locale: visibile solo sul tuo PC (non in LAN né Cloud). |
| 8765 | La porta su cui il servizio attende le richieste. |
| /health | Liveness probe (`/health`) o metadati del nodo (`/info`). |

*Schema locale: Browser (client) — `GET /health` su `127.0.0.1:8765` → `servizio.py` (processo, PID attivo) ← legge all’avvio — `config.json` (porta 8765, su disco).*

## 21 · Tre percorsi e cambio porta 12-Factor

1. Prova `/health` (200), `/info` (200) e `/heath` (404)

`http://127.0.0.1:8765/info` · `http://127.0.0.1:8765/heath`

2. Cambia porta in `config.json` (`8766`), riavvia senza toccare il codice e apri:

`http://127.0.0.1:8766/info`

Poi ripristina `8765` in `config.json`. Ignora eventuali righe per `/favicon.ico`.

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

Principio SRE: liveness (HTTP 200) ≠ freschezza del dato. Il 200 garantisce che M01 sia aggiornato?

## 24 · Una regola Edge con due confini

Sul nodo Edge accettiamo da 0 a 60 secondi inclusi. Un valore negativo (`-1 s`) indica un orologio disallineato (timestamp futuro) e va rifiutato.

| Ritardo | Lo accetti? | Quale parte della regola usi? |
| --- | --- | --- |
| -1 secondo | Sì oppure no? | Scrivi il motivo. |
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

Che cosa restituisce per `(-1, 60)` e per `(60, 60)`? Perché entrambi sono sbagliati?

## 26 · Quale test fallisce?

Compila “Prima” per i quattro casi (`-1, 59, 60, 61`)

```powershell
python banco.py
```

Verifica anche che la funzione usi il parametro limite

```powershell
python -m unittest -v test_banco test_limite
```

Cerca FAIL (3 fallimenti su 4 test): il rosso dimostra che i test rilevano entrambi i difetti.

## 27 · Correggi entrambi i confini

Aggiorna la riga `return` in `banco.py` per verificare sia il limite inferiore (`0`) sia `limite`. Lascia invariati i file di test e ripeti i comandi.

```powershell
python banco.py
```

```powershell
python -m unittest -v test_banco test_limite
```

Compila “Dopo”. Prevedi anche `(31, 30)`, `(90, 120)` e `(-1, 30)` verificati da `test_limite.py`.

## 28 · Che cosa dimostra la seconda prova?

| Ritardo | Atteso | Prima della modifica | Dopo la modifica |
| --- | --- | --- | --- |
| -1 s | … | … | … |
| 59 s | … | … | … |
| 60 s | … | … | … |
| 61 s | … | … | … |

Confronta le tre colonne con un compagno.

Da rosso a verde: come dimostri che la regola rispetta entrambi i confini per qualsiasi limite?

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

Riavvia il servizio, controlla `/health` e `/info`, poi fermalo.

Quale programma ti ha mostrato il tempo trascorso dalla misura? Che cosa hai verificato con il browser?

## 32 · Che cosa succede dopo 120 secondi?

E05 registra 68 °C alle 10:01:00 UTC. Per la freschezza di M01 ipotizziamo un tempo trascorso da 0 a 120 secondi inclusi. Il limite di 60 secondi vale solo per il banco.

| Ora del controllo | Tempo trascorso da E05 | Useresti la misura? |
| --- | --- | --- |
| 10:03:00 | 120 secondi | Motiva la scelta. |
| 10:03:01 | 121 secondi | Motiva la scelta. |

Come formuleresti il requisito per evitare ambiguità?

## 33 · Dove gira cosa? Campo (OT) · Edge · Cloud

| Livello | Funzioni di M01 | Protocollo e motivazione |
| --- | --- | --- |
| Campo (OT) | Arresto emergenza (ms), sensori | Bus di campo / PLC: sicurezza fisica, zero rete esterna. |
| Edge (fabbrica) | Freschezza, `/health`, `/info`, JSONL | HTTP locale per API/probe; continua anche senza internet. |
| Cloud (remoto) | Dashboard 50 motori, training ML | MQTT (publish–subscribe, da L4) per inviare flussi da Edge. |

Dove eseguiresti l’inferenza ML in turno (Edge o Cloud)? Motiva su latenza, offline e costi.

## 34 · Il mio primo turno

Consegna solo la copia personale di primo-turno.md, salvata fuori dalla cartella estratta (o del gruppo). Compila tutte e sette le voci.

- Cartella di avvio, differenza fra file e processo e ruolo del nodo Edge.
- PID, risposte di `/health`, `/info`, `/heath`, prova porta `8766` e arresto con Ctrl+C.
- Test falliti, correzione sui due confini (`-1..60`) e passaggio da rosso a verde (4/4).
- I due picchi CPU, tempo trascorso di M01 alle 10:00 e scelta motivata OT · Edge · Cloud.

Quale domanda porterai al capoturno? Prima di uscire ferma il servizio.
