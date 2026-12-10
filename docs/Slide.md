# UFS 03 · Lezione 01

Trascrizione delle 43 slide per la classe. Le tabelle seguono l’ordine delle slide e i comandi si possono copiare. [Apri le slide in PDF](Slide.pdf).

## 01 · DevOps, IoT e Digital Thread

Keneth Arias

## 02 · La roadmap delle 48 ore (zero filler)

48 ore in 12 lezioni

- 4 ore · Fondamenti IT, Edge e Cloud (starter pack)
- 40 ore · Progetto reale sul motore M01 (let’s cook)
- 4 ore · Collaudo finale e difesa individuale (boss fight)

- Requisiti, Git e DevOps
- IoT, telemetria e MQTT
- Docker e integrazione continua
- Digital Twin e Digital Thread
- Modelli predittivi, cloud e rilascio

Argomenti

## 03 · Cosa saprai fare a fine corso (no cap)

- Lanciare un microservizio e capire al volo perché una richiesta va KO.
- Fixare un bug nel codice e provarlo con un test verde (W garantita).
- Tenere in piedi lo stato di M01 anche con messaggi sballati o doppi.
- Mettere a confronto la previsione ML con la temperatura reale.
- Ricostruire tutta la lore: dall’ordine di manutenzione fino al singolo dato.

## 04 · Voto finale (spoiler: oggi chill)

- Split chiaro: 60 punti al progetto di squadra + 40 alla prova individuale.
- In team da 3–4 consegnate il progetto e le istruzioni per rifarlo partire.
- Plot twist: un’altra squadra testa la vostra app su un altro PC.
- Ognuno difende una propria modifica e fa vedere il test che la prova.
- Oggi è senza voto: solo diagnosi per partire tutti locked in.

## 05 · Setup lampo: da dove si parte?

- Estrai UFS03-Aula-Laptop.zip in una cartella dove puoi scrivere (non dentro lo ZIP!).
- Apri Inizia-qui.pdf: pag. 2 è il piano B su carta se il PC fa storie.
- Resta nella cartella di Aula.html per usare simulatore e sensore PC.
- Alla slide 22 si entra in M01: se vedi avvio.py, sei nel posto giusto.
- Segui M01/Lezione-01.pdf e salva la tua copia di primo-turno.md fuori dallo ZIP.

## 06 · Fondamenti IT, Edge e Cloud

Keneth Arias

## 07 · Il caso M01: motore, UI e missione

Tre cose prima di iniziare

- Motore M01: nastro trasportatore del lotto L17 (dati sintetici, zero impianti reali). Resta il progetto di tutte le 48 ore.
- UI (Aula.html): dashboard locale nel browser con 2 tab: 01 Motore M01 (display, voto e arrivi) e 02 Portatile (CPU e RAM del tuo PC).

Obiettivo di oggi: trasforma il PC in un nodo Edge, lancia il microservizio, fixa 2 bug in Python e la mappa OT · Edge · Cloud.

## 08 · POV: guardi questo display. Ti fidi o è sus?

La lore del turno M01

Sono le 10:00 UTC: il display spara 68 °C, carico al 94%, mancano 5 minuti a fine lotto L17.

Prima di fermare tutto o ignorare l’allarme, che dato ti manca per non essere cooked?

## 09 · Terminale check: sei nella cartella giusta?

Apri la cartella con Aula.html, clicca la barra degli indirizzi in alto, scrivi powershell e premi Invio. Easy.

Get-Location  (o pwd)

Ti dice esattamente dove sei (zero rischi di lanciare comandi a caso).

Get-ChildItem  (o ls)

Ti mostra tutti i file e le cartelle a portata di mano.

Se vedi Prepara-Aula.ps1, sensore_pc.py e M01 sei a posto. W!

## 10 · PowerShell vs Bash: due shell, stessi alias

| Cosa fai | PowerShell (Windows) | Bash (Linux/macOS) · alias PS |
| --- | --- | --- |
| Dove sono? | Get-Location | pwd   (identico in entrambe) |
| Lista file | Get-ChildItem | ls   (identico in entrambe) |
| Cambia cartella | Set-Location M01 | cd M01   (identico in entrambe) |
| Leggi un file | Get-Content config.json | cat config.json   (alias comune) |
| Pulisci / crea | Clear-Host · New-Item -Type Dir | clear · mkdir nome   (alias comuni) |

PowerShell (Windows, a oggetti) vs Bash (Linux/Edge/Docker, a testo): gli alias pwd, ls, cd, cat, clear e mkdir girano su entrambe! Occhio solo ai flag (es. -la).

## 11 · Vibe check della postazione: cosa c’è già?

Lancia il check automatico

.\Prepara-Aula.ps1

Bastano Python 3.11+, un editor e un browser. Se lo script suggerisce py -3, usa quello al posto di python ovunque.

Manca qualcosa? Installa solo dopo l’OK del docente

.\Prepara-Aula.ps1 -Installa

Chiudi e riapri PowerShell, poi rilancia il check. Git entra in scena a L3.

## 12 · Intanto che il setup gira...

Tutto verde (W)

- Apri Aula.html e clicca su Motore M01.
- Vota a caldo senza spoilerarti il registro!
- Trova sensore_pc.py e dagli un’occhiata nell’editor.

Qualcosa si inceppa? (no panic)

- Segnati comando esatto ed errore (niente “non va”).
- Chiama il docente. Intanto vai di piano B su Inizia-qui.pdf p. 2 in coppia (copri la tabella prima di votare!).
- Appena il PC è pronto, fai anche tu la run dal vivo.

## 13 · Ripasso lampo: cosa succede dentro un nodo?

| Componente | Che cosa fa durante l'avvio |
| --- | --- |
| Disco | Memoria fissa: salva codice e file anche a PC spento. |
| Sistema operativo | Il regista: lancia il processo e distribuisce CPU/RAM. |
| RAM | Scrivania veloce: tiene solo ciò che gira adesso. |
| CPU | Il cervello che macina le istruzioni una dopo l’altra. |

Speedrun check: ogni processo vivo ha un PID. Se chiudi il programma, cosa sopravvive sul disco?

## 14 · I 3 livelli: Campo (OT) · Edge · Cloud

| Livello | Tempi e vincoli | Ruolo sul sistema M01 |
| --- | --- | --- |
| Campo (OT) | Millisecondi · sicurezza | Sensori e blocchi d’emergenza a bordo macchina: zero internet, zero scherzi. |
| Edge (fabbrica) | Secondi · opera offline | Filtra dati, salva buffer JSONL offline e decide sul turno in locale. |
| Cloud (remoto) | Minuti/ore · elastico | Visione globale multi-fabbrica, archivio storico e training ML pesante. |

Domanda al volo (ponte Parte 1): oggi il tuo PC con sensore_pc.py e servizio.py in quale livello sta giocando?

## 15 · JSON, JSONL e dati nei database NoSQL

| Modello NoSQL | Forma del dato | Esempi e uso in fabbrica / Cloud |
| --- | --- | --- |
| Document (JSON) | Documenti semi-strutturati { } | MongoDB: eventi sensore, config.json, payload flessibili. |
| Key-Value | Coppia chiave → valore | Redis: stato live del motore M01, cache velocissime. |
| Time-Series / Colonne | Serie temporali (ts + misure) | InfluxDB / Cassandra: milioni di letture CPU e °C al sec. |
| Grafi (Graph DB) | Nodi + relazioni | Neo4j: dipendenze impianto, filiera e Digital Thread. |
| Blob / Non strutturati | File grezzi (img, audio, log) | Object Storage (S3/Blob): foto difetti, audio vibrazioni, Data Lake. |

JSON = coppie {"chiave": valore} (stringhe, numeri, booleani, null, liste). JSONL = 1 JSON per riga: perfetto per stream e log su Edge senza caricare tutto in RAM!

## 16 · Glow up: il tuo portatile diventa un nodo Edge

Dalla cartella di Aula.html cambia PC07 col tuo numero nel registro GEOP (PC01–PC29). Prima di partire, chiudi l’editor!

python sensore_pc.py --id PC07

- Lo script cattura 15 campioni reali di CPU e RAM (circa 1 al secondo).
- Al 5° secondo apri l’editor e segnati il campione (o l’ora UTC) in cui l’hai aperto.
- Il file JSONL in misure è il tuo buffer locale store-and-forward: regge anche a Wi-Fi spento.

## 17 · Dentro sensore_pc.py: com'è fatto lo script

| Blocco dello script | Funzioni / moduli | Cosa fa in pratica |
| --- | --- | --- |
| 1. Import & struct | ctypes, json, argparse | Importa solo moduli standard e mappa Memoria di Windows. |
| 2. API Windows | apri_contatori(), tempi() | Chiama kernel32.dll (GetSystemTimes e GlobalMemoryStatusEx). |
| 3. Calcolo metriche | carico_cpu(), carico_ram() | Trasforma i tick grezzi in CPU % e RAM % (0-100). |
| 4. Loop campionamento | acquisisci() + yield | Dorme 1 s tra una lettura e l'altra e genera un dict UTC (Z). |
| 5. CLI & file JSONL | main() + __main__ | Valida --id (PC01-PC29), scrive in misure/*.jsonl con flush(). |

Zero librerie esterne: usa solo la standard library di Python! Se premi Ctrl+C, il blocco except KeyboardInterrupt salva comunque le righe già scritte.

## 18 · Vediamo i dati nel grafico

Apri Aula.html e scegli Portatile

Clicca “Scegli il file JSONL”, pesca il file in misure e segnati subito picco CPU e campione prima di sovrascriverlo.

Rifai la run sullo stesso PC tenendo l’editor chiuso. Confronta i due picchi: anche se sono vicini, vale oro!

## 19 · Spotta il picco della CPU

15 campioni di PC07

Asse X = numero campione. A colpo d’occhio, dov’è lo spike della CPU?

Plot twist: basta quello spike per dire al 100% che è stato l’editor? (Spoiler: no cap, guarda i processi in background!)

## 20 · Radiografia di una riga JSONL

In JSONL ogni riga è un evento completo (qui è spezzata solo per farla entrare nella slide).

{"asset_id":"PC07", "event_id":"4daef6413e2d-001", "ts":"2026-12-08T18:31:45.376Z", "cpu_pct":5.1, "ram_pct":27}

asset_id = chi parla (nodo Edge), event_id = ID unico del campione, ts con Z = ora UTC universale (zero drammi di fuso orario col Cloud).

Quiz lampo: quali campi cambiano sempre a ogni riga e quali possono restare uguali?

## 21 · Anatomia di M01: ogni file al suo posto

| File nella cartella M01 | Che cosa contiene | Quando aprirlo |
| --- | --- | --- |
| servizio.py / avvio.py | Codice Python | Il cervello Python: uguale sul tuo PC, su Edge o in Cloud. |
| config.json | Porta e ID del motore | Regola 12-Factor: cambi porta/stazione qui senza toccare codice. |
| dati/eventi.jsonl | Misure del motore | Coda/buffer locale delle letture arrivate dal campo. |
| dati/turno.log | Registro del turno | Diario di bordo del turno: INFO, WARN e drammi ERROR. |

Perché scrivere la porta fissa nel codice è un red flag gigante? Dimmi il motivo dietro config.json!

## 22 · Prima run in M01: si parte

cd M01

Skippa questo comando se sei già davanti ad avvio.py.

python --version

Check versione: serve almeno Python 3.11.

python avvio.py

Guarda la schermata del motore M01 sul terminale.

Notice anything? Il prompt torna subito libero: perché questo processo è già finito?

## 23 · Dentro avvio.py: 16 righe one-shot

| Blocco di avvio.py | Codice chiave | Cosa fa in pratica |
| --- | --- | --- |
| 1. Import & percorso | Path(__file__).parent / 'dati' | Trova dati/eventi.jsonl vicino allo script, ovunque lo sposti. |
| 2. Lettura JSONL | read_text().splitlines() + json.loads | Legge le prime 5 righe e trasforma ogni riga JSON in dict Python. |
| 3. Filtro & stampa | next(... if event_id == 'E02') | Pesca il campione E02 e stampa 68 °C sul display del terminale. |
| 4. Flag da CLI | if '--ora' in sys.argv | Con --ora calcola i 240 s trascorsi; con --eventi stampa tutte le righe. |

Script CLI lampo: legge il file, stampa il risultato ed esce subito (il PID sparisce e il prompt torna libero)!

## 24 · Accendiamo il microservizio Edge

Lancialo UNA sola volta da M01 e lascia il terminale aperto (è vivo!).

python servizio.py

- Segnati il PID e cercalo in Gestione attività (Ctrl+Shift+Esc → Dettagli). Provi ad aprirne un secondo sulla 8765? Bloccato!
- Ora il processo sta in ascolto: il tuo browser fa da client.
- Apri /health (liveness probe) e /info (identità del nodo).

## 25 · Dentro servizio.py: com'è fatto il microservizio

| Blocco di servizio.py | Codice chiave | Cosa fa in pratica |
| --- | --- | --- |
| 1. Config 12-Factor | config.json -> porta, stazione | Legge porta (1024-65535) e ID motore da file esterno. |
| 2. Rotte HTTP | Richiesta.do_GET() | Risponde 200 JSON su /health e /info, 200 icona su /favicon.ico, 404 sul resto. |
| 3. Blocco doppia istanza | allow_reuse_address = False | Su ServerLocale(HTTPServer) impedisce 2 processi sulla stessa porta. |
| 4. Loop infinito | s.serve_forever() | Resta vivo su 127.0.0.1 e stampa il PID finché non premi Ctrl+C. |
| 5. Uscita pulita | except KeyboardInterrupt | Cattura Ctrl+C, chiude il socket e rilascia la porta (exit 2 su errore). |

54 righe di Python puro (standard library http.server): resta sempre acceso in ascolto finché non gli mandi Ctrl+C!

## 26 · Decodifica l’URL: cosa c’è dietro 127.0.0.1?

http://127.0.0.1:8765/health

| Parte | Significato nella prova |
| --- | --- |
| http | La lingua usata dal browser (in chiaro, ok solo in locale!). |
| 127.0.0.1 | “Casa mia” (loopback): parla solo col tuo PC, invisibile fuori. |
| 8765 | Il citofono/porta su cui il microservizio sta ascoltando. |
| /health | La risorsa chiesta: /health (sei vivo?) o /info (chi sei?). |

- Browser (client)
- Invia richiesta HTTP

- GET /health →
- 127.0.0.1:8765

- servizio.py (processo)
- In ascolto · PID attivo

- ← legge
- all’avvio

- config.json
- Porta 8765 (su disco)

## 27 · 3 rotte HTTP + sfida porta 8766

1. Pinga /health (200), /info (200) e il typo /heath (404):

http://127.0.0.1:8765/info   ·   http://127.0.0.1:8765/heath

2. Flex 12-Factor: cambia porta in 8766 in config.json (zero tocchi al Python!), riavvia e apri:

http://127.0.0.1:8766/info

Poi rimetti 8765 in config.json. Bonus: anche /favicon.ico ora risponde 200 con l'icona M01!

## 28 · Ctrl+C: cosa succede quando stacchi la spina?

Torna sul terminale del servizio, schiaccia Ctrl+C e ricarica /health nel browser.

Nel browser

Che errore ti tira il browser ora che dall’altra parte non risponde nessuno?

Nel terminale

Esce un 404 o proprio zero HTTP? Guarda Gestione attività: il PID sparisce, ma servizio.py sul disco resta lì chill.

## 29 · 200 OK vs 404 vs spento (occhio al 200!)

| Prova | Risultato | Prima verifica |
| --- | --- | --- |
| /health con servizio attivo | HTTP 200 | Vivo e vegeto: leggi il JSON. |
| /heath con servizio attivo | HTTP 404 | Il server c’è, è la rotta sbagliata (skill issue nel typo!). |
| /health dopo Ctrl+C | Nessuna risposta HTTP | Server spento o porta diversa: zero HTTP. |

Regola d’oro SRE: HTTP 200 (liveness) ≠ dato fresco! Il 200 da solo ti dice se M01 è aggiornato? Spoiler: no cap, NO.

## 30 · Regola Edge: due confini da non bucare

Accettiamo solo da 0 a 60 secondi inclusi. Un -1 s è un orologio sballato (dato dal futuro = sus) e va scartato subito.

| Ritardo | Lo accetti? | Quale parte della regola usi? |
| --- | --- | --- |
| -1 secondo | Sì oppure no? | Scrivi il motivo. |
| 59 secondi | Sì oppure no? | Scrivi il motivo. |
| 60 secondi | Sì oppure no? | Scrivi il motivo. |
| 61 secondi | Sì oppure no? | Scrivi il motivo. |

Prima di spiare banco.py, metti le tue previsioni nella colonna “Atteso” su Lezione-01.pdf p. 2!

## 31 · Sotto il cofano di entro_limite (trova i 2 bug!)

def entro_limite(secondi, limite):

return secondi < limite

- def apre la funzione; secondi e limite sono gli input.
- L’operatore < controlla solo se il primo numero è strettamente minore.
- return spara indietro True o False a chi ha chiamato la funzione.

POV: il sensore arriva dal futuro (-1 s) e la funzione dice True?! Perché (-1, 60) e (60, 60) sono entrambi un L?

## 32 · Test in rosso: fail o salvavita?

Lancia il banco e compila “Prima” su -1, 59, 60 e 61:

python banco.py

Lancia i test automatici (anche sul parametro limite):

python -m unittest -v test_banco test_limite

3 FAIL su 4! Qui il rosso è un W: ti ha sgamato subito entrambi i bug prima di andare in produzione.

## 33 · Let him cook: fixa banco.py

Sistema la sola riga return in banco.py (sia 0 sia limite). Non toccare i test (barare sui test = red flag totale) e rilancia:

python banco.py

python -m unittest -v test_banco test_limite

Compila “Dopo” e prevedi al volo (31, 30), (90, 120) e (-1, 30) di test_limite.py!

## 34 · Da rosso a verde: 4/4 test OK (clean W!)

| Ritardo | Atteso | Prima della modifica | Dopo la modifica |
| --- | --- | --- | --- |
| -1 s | False | True | … |
| 59 s | True | True | … |
| 60 s | True | False | … |
| 61 s | False | False | … |

return ________________________

Glow up completato: 4/4 verdi! (31/30 → False, 90/120 → True, -1/30 → False). Chi hardcoda 60 resta cooked.

## 35 · Indagine sul flusso M01: cosa resta sul display?

| Ordine di arrivo | ID evento | Ora della misura (UTC) | Temperatura |
| --- | --- | --- | --- |
| 1 | E01 | 09:55 | 66,5 °C |
| 2 | E02 | 09:56 | 68 °C |
| 3 | E02 | 09:56 | 68 °C |
| 4 | E03 | 09:54 | 52 °C |
| 5 | E04 | 09:58 | Mancante |

Alle 10:00 UTC tra duplicati, ritardi e buchi, quale lettura vince? Calcola a mano il tempo trascorso prima di aprire lo spoiler!

## 36 · Stessi 68 °C, due storie completamente diverse

E02 (09:56): alle 10:00 ha già 240 s (stantio = L).

E05 (10:01): appena arrivato, 0 s (fresco = W).

## 37 · Boss check senza appunti: riparti da zero

Chiudi tutto, riapri un terminale nuovo in M01 e rifai il giro senza sbirciare. Il compagno fa da giudice, poi cambio ruolo!

Conferma col terminale il tempo trascorso delle 10:00.

Riaccendi il servizio, testa /health e /info, poi Ctrl+C pulito.

Quick recap: quale script ti ha dato il tempo trascorso e cosa hai controllato davvero dal browser?

## 38 · Limite 120 s: 1 secondo cambia tutto

E05 misura 68 °C alle 10:01:00 UTC. Ipotizziamo per M01 una freschezza da 0 a 120 s inclusi (i 60 s erano solo per il banco di prova).

| Ora del controllo | Tempo trascorso da E05 | Useresti la misura? |
| --- | --- | --- |
| 10:03:00 | 120 secondi | Motiva la scelta. |
| 10:03:01 | 121 secondi | Motiva la scelta. |

Come scriveresti la regola per non lasciare zero zone grigie al team? (Spoiler: ci lavoriamo in L2!)

## 39 · Final boss: dove gira cosa? OT · Edge · Cloud

| Livello | Funzioni di M01 | Protocollo e motivazione |
| --- | --- | --- |
| Campo (OT) | Arresto emergenza (ms), sensori | Bus di campo / PLC: sicurezza fisica, zero internet. |
| Edge (fabbrica) | Freschezza, /health, /info, JSONL | HTTP locale (/health, /info): lavora offline. |
| Cloud (remoto) | Dashboard 50 motori, training ML | MQTT (pub/sub, da L4) per flussi da Edge. |

Hot take: l’inferenza ML in turno sta su Edge o in Cloud? Motiva su latenza, offline e costi!

## 40 · GG! Consegna finale del tuo primo turno

Salva la tua copia di primo-turno.md (es. PC07-primo-turno.md) e caricala nella cartella Google Drive del corso (link nel README e su questa slide).

- Cartella di avvio, differenza fra file e processo e ruolo del nodo Edge.
- PID, risposte di /health, /info, /heath, prova porta 8766 e arresto con Ctrl+C.
- Test falliti, correzione sui due confini (-1..60) e passaggio da rosso a verde (4/4).
- I due picchi CPU, tempo trascorso di M01 alle 10:00 e scelta motivata OT · Edge · Cloud.

Scrivi la domanda killer per il capoturno di L2, e prima di uscire fai Ctrl+C sul servizio!

## 41 · Recap L1: fatto oggi, nuovi temi e next step

| Fase | Cosa porti a casa oggi | Ponte verso il seguito |
| --- | --- | --- |
| Fatto in lab | PC come nodo Edge (sensore_pc.py), microservizio M01 (/health, /info, porta 8766), fix 2 confini in banco.py (4/4 test verdi). | Hai già toccato file, PID, API HTTP, 12-Factor e test automatici. |
| Nuovi temi | PowerShell vs Bash (pwd/ls), JSON/JSONL e NoSQL, anatomia Python (one-shot vs server), liveness ≠ freschezza, clock skew (-1 s). | Tutta la teoria di UFS03-Parte1 (IIoT, Big Data, Cloud) vista nel codice. |
| Prossimi step | L2: intervista al capoturno e requisiti R01–R03. Poi Git (L3), broker MQTT (L4), Docker/CI (L5), Digital Twin/Thread (L6–L7), ML (L8–L9). | Conserva primo-turno.md e la domanda killer per aprire la Lezione 2! |

GG su tutta la linea! Oggi hai acceso il tuo primo nodo Edge: dalla Lezione 2 si costruisce il prototipo M01 completo.

## 42 · Se eri assente: guida e fix su Windows

| Se ti blocchi a casa | Causa probabile (Windows) | Come risolvere al volo |
| --- | --- | --- |
| PowerShell blocca .ps1 | File scaricato da internet / ExecutionPolicy | Clic destro sullo ZIP → Proprietà → Annulla blocco, oppure salta a python --version. |
| python non trovato | Manca PATH o apre Microsoft Store | Usa py -3; se manca, installa Python 3.11+ da python.org spuntando Add to PATH. |
| FileNotFoundError | Terminale nella cartella sbagliata | Controlla con pwd e ls, poi entra nel progetto con cd M01. |
| WinError 10048 | Porta 8765 già occupata da un altro terminale | Chiudi la vecchia finestra o termina python.exe in Gestione attività. |

Recupero da casa (~60 min): segui Recupero-Assenti.md nel repo (con autoverifica a spoiler) e carica primo-turno.md nella cartella Google Drive!

## 43 · Glossario lampo L1 (tutti i termini in 1 slide)

| Termini chiave | Cosa significano in breve | Dove li hai visti oggi |
| --- | --- | --- |
| PID · Loopback | ID processo attivo · 127.0.0.1 (solo tuo PC) | Gestione attività e URL locale di servizio.py. |
| Liveness · Freschezza | Server vivo (200) vs tempo trascorso dal dato | /health 200 non dimostra che M01 sia aggiornato. |
| 12-Factor · Clock skew | Config esterna (config.json) · ritardo < 0 | Cambio porta 8766 senza codice; -1 s rifiutato in banco.py. |
| JSONL · Store-and-forward | 1 oggetto JSON per riga · buffer su disco | File misure/*.jsonl con flush() e dati/eventi.jsonl. |
| OT · Edge · Cloud | Bordo macchina · fabbrica offline · remoto | Matrice finale L1 + HTTP (API) vs MQTT (flussi da L4). |

Ripasso rapido di UFS03-Parte1 prima di L2: 06 Industrial IIoT (pp. 5, 44, 56) e 09 Big Data (pp. 16–22, 35–36).
