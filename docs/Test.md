# Il mio primo turno · Prova individuale

Hai circa 25 minuti, distribuiti tra le attività. La prova non ha voto: puoi usare questo file di testo oppure la [scheda PDF compilabile](Test.pdf). Lavora su una copia locale e annota i risultati che osservi.

**Nome o codice personale** … · **Banco** … · **Data** …

## 1. File, processo e risorse · 3 minuti

Salvi `sensore_pc.py`, lo esegui e aspetti che termini. Che cosa resta sul disco? Che cosa identificava il PID? Spiega il ruolo di CPU e RAM durante la prova.

## 2. Il portatile come sensore · 4 minuti

Registra due serie da 15 campioni sullo stesso PC. Solo nella prova A apri l’editor dopo 5 secondi. Annota il primo picco CPU prima di caricare la seconda serie in Aula.html. Se lavori su carta usa A = 12% e B = 8%.

- Picchi CPU A e B in percentuale …
- Campo che identifica il PC …
- Campo che identifica l’evento …
- Il confronto basta per attribuire il picco all’editor? Motiva la risposta.

## 3. Dal progetto al servizio · 3 minuti

Apri il terminale dove si trova Aula.html. Entra nella cartella del progetto, controlla la porta nel file corretto e avvia il servizio. Lascia il terminale aperto.

| Cartella di avvio | File della porta | Comando di avvio | PID | Porta |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

## 4. Tre richieste al servizio locale · 4 minuti

Apri nel browser l’indirizzo stampato. Cambia solo il percorso per la seconda prova. Poi ferma il processo con **Ctrl+C** e riprova il percorso iniziale.

| Prova | Codice HTTP o esito | Che cosa verifichi per prima cosa? |
| --- | --- | --- |
| `/health` con servizio attivo | … | … |
| `/heath` con servizio attivo | … | … |
| `/health` dopo Ctrl+C | … | … |

Spiega a voce in quale caso il servizio ha risposto segnalando un errore e da che cosa lo riconosci.

## 5. Prevedi, poi esegui · 3 minuti

Il banco ammette ritardi non negativi fino a 60 secondi inclusi. A file chiuso scrivi `True` o `False` in **Atteso**. Poi esegui `python banco.py` e riempi **Prima**. Lascia **Dopo** per il punto 6.

| Ritardo | Atteso | Prima | Dopo |
| --- | --- | --- | --- |
| 59 s | … | … | … |
| 60 s | … | … | … |
| 61 s | … | … | … |

## 6. Correggi una sola condizione · 3 minuti

Esegui `python -m unittest -v test_banco test_limite`. Cambia un operatore in `banco.py`, salva e ripeti entrambe le prove senza modificare i test. Completa **Dopo**.

- Nome del test fallito …
- Riga corretta con `return` …
- Esito finale dei test …

Perché cambia una sola riga? Prevedi gli esiti di `entro_limite(31, 30)` e di `entro_limite(90, 120)`.

## 7. Quale lettura resta sul display? · 3 minuti

Alle 10:00 UTC sono arrivati questi cinque messaggi. Conta ogni ID una sola volta e scegli la temperatura presente con l’ora di misura più recente. Motiva gli scarti e calcola l’età in secondi.

| Ordine di arrivo | ID evento | Ora UTC | Temperatura |
| --- | --- | --- | --- |
| 1 | E01 | 09:55 | 66,5 °C |
| 2 | E02 | 09:56 | 68 °C |
| 3 | E02 | 09:56 | 68 °C |
| 4 | E03 | 09:54 | 52 °C |
| 5 | E04 | 09:58 | Mancante |

Dopo il calcolo verifica con `python avvio.py --ora`. Che cosa puoi concludere se anche `/health` risponde 200?

## 8. Una domanda per il capoturno · 2 minuti

E05 misura ancora 68 °C alle 10:01:00 UTC. Ipotizza che M01 accetti età da 0 a 120 secondi inclusi. Useresti la misura alle 10:03:00 e alle 10:03:01? Motiva e scrivi una domanda per la prossima lezione.

Conserva i risultati nella tua copia personale di [primo-turno.md](../M01/primo-turno.md), fuori dalla cartella estratta (o del gruppo).
