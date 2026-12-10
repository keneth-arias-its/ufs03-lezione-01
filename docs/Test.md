# Il mio primo turno · Prova individuale

Hai circa 25 minuti, distribuiti tra le attività. La prova non ha voto: puoi usare questo file di testo oppure la [scheda PDF compilabile](Test.pdf). Lavora su una copia locale e annota i risultati che osservi.

**Nome o codice personale** … · **N. GEOP (PC01–PC29)** … · **Data** …

## 1. Nodo locale e livelli OT · Edge · Cloud · 3 minuti

Salvi `sensore_pc.py`, lo avvii e attendi che termini. Che cosa rimane sul disco e che cosa identificava il PID? In quale livello (**Campo OT · Edge · Cloud**) opera oggi il portatile e perché il file JSONL funge da buffer locale?

## 2. Il portatile come nodo Edge · 4 minuti

Registra due serie da 15 campioni sullo stesso PC. Solo nella prova A apri l’editor dopo 5 secondi. In `Aula.html` annota il primo picco CPU prima di caricare la seconda serie. Se lavori su carta, usa A = 12% e B = 8%.

- Picchi CPU A e B in percentuale …
- Campo che identifica il nodo Edge …
- Campo che identifica l’evento …
- Il confronto basta per attribuire il picco all’editor? Motiva la risposta.

## 3. Microservizio Edge e configurazione 12-Factor · 3 minuti

Entra in `M01`, controlla `config.json`, avvia `servizio.py` e verifica il PID in Gestione attività. Poi cambia la porta a `8766` in `config.json` senza toccare il codice Python, riavvia e verifica `/info` (infine ripristina `8765`).

| Cartella di avvio | File configurazione | Comando di avvio | PID | Risposta `/info` (porta 8766) |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

## 4. Richieste al servizio locale e arresto · 4 minuti

Con il servizio attivo su `8765`, apri `/health`, `/info` e `/heath`. Poi arresta il processo con **Ctrl+C** e riprova `/health`.

| Prova | Codice HTTP o esito | Prima verifica da fare |
| --- | --- | --- |
| `/health` e `/info` con servizio attivo | … | … |
| `/heath` con servizio attivo | … | … |
| `/health` dopo Ctrl+C | … | … |

Spiega che cosa accade se avvii una seconda istanza sulla stessa porta e come distingui un `404` da un processo fermo.

## 5. Prevedi i due confini, poi esegui · 3 minuti

Sul nodo Edge la regola accetta un tempo trascorso da **0 a 60 secondi inclusi** (`-1 s` = orologio disallineato, va rifiutato). Prima di aprire `banco.py` compila **Atteso**, poi esegui `python banco.py` e compila **Prima**.

| Ritardo | Atteso | Prima | Dopo |
| --- | --- | --- | --- |
| -1 s | … | … | … |
| 59 s | … | … | … |
| 60 s | … | … | … |
| 61 s | … | … | … |

## 6. Correggi entrambi i confini (Rosso → Verde) · 3 minuti

Esegui `python -m unittest -v test_banco test_limite`. Aggiorna la riga `return` in `banco.py`, salva e ripeti entrambe le prove senza modificare i test. Compila **Dopo**.

- Test falliti inizialmente (rosso) …
- Riga corretta con `return` …
- Esito finale (verde) …

Quali due casi cambiano e perché? Prevedi gli esiti di `(31, 30)`, `(90, 120)` e `(-1, 30)`.

## 7. Quale lettura resta sul display? · 3 minuti

Alle 10:00 UTC sono arrivati questi cinque messaggi. Conta ogni ID una sola volta e scegli la misura valida più recente. Motiva gli scarti e calcola il tempo trascorso in secondi.

| Ordine di arrivo | ID evento | Ora UTC | Temperatura |
| --- | --- | --- | --- |
| 1 | E01 | 09:55 | 66,5 °C |
| 2 | E02 | 09:56 | 68 °C |
| 3 | E02 | 09:56 | 68 °C |
| 4 | E03 | 09:54 | 52 °C |
| 5 | E04 | 09:58 | Mancante |

Verifica con `python avvio.py --ora`. Perché `HTTP 200` su `/health` (*liveness*) non dimostra la freschezza di M01?

## 8. OT · Edge · Cloud e domanda al capoturno · 2 minuti

E05 misura 68 °C alle 10:01:00 UTC (ipotesi freschezza `0..120 s` inclusi): la useresti alle 10:03:00 e alle 10:03:01? Indica poi dove eseguiresti l’inferenza ML in turno (Edge o Cloud, motivando) e scrivi una domanda per L2.

Conserva i risultati nella tua copia personale di [primo-turno.md](../M01/primo-turno.md), fuori dalla cartella estratta (o del gruppo).
