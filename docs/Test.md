# Il mio primo turno · Prova individuale

Hai circa 25 minuti, distribuiti tra le attività. La prova non ha voto: puoi usare questo file di testo oppure la [scheda PDF compilabile](Test.pdf). Lavora su una copia locale e annota i risultati che osservi.

**Nome o codice personale** … · **Banco** … · **Data** …

## 1. File, processo e risorse · 3 minuti

Salvi `sensore_pc.py`, lo avvii e attendi che termini. Che cosa rimane sul disco? Che cosa identificava il PID? Spiega il ruolo di CPU e RAM durante la prova.

## 2. Il portatile come sensore · 4 minuti

Registra due serie da 15 campioni sullo stesso PC. Solo nella prova A apri l’editor dopo 5 secondi. In Aula.html annota il primo picco CPU prima di caricare la seconda serie. Se lavori su carta, usa i valori di esempio A = 12% e B = 8%.

- Picchi CPU A e B in percentuale …
- Campo che identifica il PC …
- Campo che identifica l’evento …
- Il confronto basta per attribuire il picco all’editor? Motiva la risposta.

## 3. Dal progetto al servizio · 3 minuti

Apri il terminale nella cartella di Aula.html. Entra nella cartella del progetto, controlla la porta nel file corretto e avvia il servizio. Annota il PID del tuo processo e lascia il terminale aperto.

| Cartella di avvio | File della porta | Comando di avvio | PID | Porta |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

## 4. Tre richieste al servizio locale · 4 minuti

Apri nel browser l’indirizzo stampato. Per la seconda prova modifica soltanto il percorso. Poi arresta il processo con **Ctrl+C** e riprova il percorso iniziale.

| Prova | Codice HTTP o esito | Prima verifica da fare |
| --- | --- | --- |
| `/health` con servizio attivo | … | … |
| `/heath` con servizio attivo | … | … |
| `/health` dopo Ctrl+C | … | … |

Spiega a voce in quale caso il servizio ha risposto segnalando un errore e da che cosa lo riconosci.

## 5. Prevedi, poi esegui · 3 minuti

Il banco accetta ritardi non negativi fino a 60 secondi inclusi. Prima di aprire `banco.py` scrivi `True` o `False` in **Atteso**. Poi esegui `python banco.py` e compila **Prima**, lasciando vuota **Dopo** per il punto 6.

| Ritardo | Atteso | Prima | Dopo |
| --- | --- | --- | --- |
| 59 s | … | … | … |
| 60 s | … | … | … |
| 61 s | … | … | … |

## 6. Correggi una sola condizione · 3 minuti

Esegui `python -m unittest -v test_banco test_limite`. Cambia un solo operatore in `banco.py`, salva e ripeti entrambe le prove senza modificare i test. Compila la colonna **Dopo**.

- Nome del test fallito …
- Riga corretta con `return` …
- Esito finale dei test …

Quale dei tre risultati cambia e perché? Prevedi gli esiti di `entro_limite(31, 30)` e di `entro_limite(90, 120)`.

## 7. Quale lettura resta sul display? · 3 minuti

Alle 10:00 UTC sono arrivati questi cinque messaggi. Conta ogni ID una sola volta e scegli la misura valida più recente. Motiva gli scarti e calcola il tempo trascorso in secondi.

| Ordine di arrivo | ID evento | Ora UTC | Temperatura |
| --- | --- | --- | --- |
| 1 | E01 | 09:55 | 66,5 °C |
| 2 | E02 | 09:56 | 68 °C |
| 3 | E02 | 09:56 | 68 °C |
| 4 | E03 | 09:54 | 52 °C |
| 5 | E04 | 09:58 | Mancante |

Verifica con `python avvio.py --ora`. Se `/health` risponde 200, che cosa puoi concludere sulla temperatura di M01?

## 8. Una domanda per il capoturno · 2 minuti

E05 misura ancora 68 °C alle 10:01:00 UTC. Ipotizza una regola di freschezza per M01 da 0 a 120 secondi inclusi. Useresti la misura alle 10:03:00 e alle 10:03:01? Motiva la risposta e scrivi una domanda per la prossima lezione.

Conserva i risultati nella tua copia personale di [primo-turno.md](../M01/primo-turno.md), fuori dalla cartella estratta (o del gruppo).
