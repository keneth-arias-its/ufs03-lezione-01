# Dal file al servizio

Estrai **UFS03-Aula-Laptop.zip** in una cartella scrivibile. Apri **Inizia-qui.pdf** e resta nella cartella di **Aula.html** per il voto iniziale e il sensore. Ti servono Python 3.11 o successivo, un editor di testo e un browser.

## 1. Trova il progetto

Alla slide 18, in PowerShell, usa `Get-Location` e `Get-ChildItem` per verificare in quale cartella ti trovi. Dalla cartella di `Aula.html` entra nel progetto con `cd M01` (se vedi già `avvio.py`, sei già nella cartella giusta). Aprila nell’editor e attiva la visualizzazione delle estensioni dei file (in Windows 11: *Esplora file → Visualizza → Mostra → Estensioni nomi file*).

| File in M01 | Contenuto | Che cosa cerchi? |
| --- | --- | --- |
| avvio.py | Codice Python | Dove cambieresti le istruzioni? |
| config.json | Configurazione | Quale numero cambieresti per la porta? |
| dati/eventi.jsonl | Misure del motore | Quale motore è indicato in `asset_id`? |
| dati/turno.log | Registro di esempio | Cita un’anomalia con il suo orario. |

## 2. Avvia il primo programma

Esegui un comando per volta. Se il controllo iniziale propone `py -3` o `python3`, usalo al posto di `python` in ogni comando, compresi i test.

```text
python --version
python avvio.py
```

Il programma mostra una misura di esempio di M01 e termina. Qual è la differenza tra un file sul disco e un processo? Che cosa fanno CPU e RAM mentre il programma è attivo?

## 3. Lascia il servizio in ascolto

```text
python servizio.py
```

Avvia una sola istanza, annota il PID del processo e la porta, e lascia il terminale aperto. Se vuoi vedere il processo vivo sul sistema, apri **Gestione attività** (`Ctrl+Shift+Esc` → *Dettagli*) e cerca quel PID. Nel browser apri `http://127.0.0.1:8765/health`: il browser è il client, `127.0.0.1` indica il tuo PC e `8765` è la porta su cui il servizio è in ascolto.

Modifica soltanto il percorso in `/heath`, senza la lettera «l». Per ciascuna prova annota la risposta nel browser e il codice HTTP accanto a `GET /health` o `GET /heath` nel terminale (ignora eventuali righe per `/favicon.ico`).

### Percorso errato o processo fermo?

Premi **Ctrl+C** nel terminale e ricarica `/health` nel browser. Ricevi ancora una risposta HTTP? In Gestione attività il PID di `python.exe` scompare, mentre `servizio.py` resta sul disco. Se il servizio risponde ancora, controlla il PID e verifica se è rimasta aperta un’altra istanza nei tuoi terminali. Arresta solo i tuoi processi. *(Sfida facoltativa: cambia la porta in `config.json` in `8766`, riavvia `servizio.py` senza toccare il codice Python e prova il nuovo indirizzo.)*

# La prima modifica verificata

## 4. Prevedi il risultato prima di aprire il file

Il banco accetta ritardi non negativi fino a **60 secondi inclusi**. Prima di aprire `banco.py`, scrivi `True` o `False` nella colonna **Atteso** e motiva la risposta per il caso di 60 secondi.

| Ritardo | Atteso | Prima della modifica | Dopo la modifica |
| --- | --- | --- | --- |
| 59 s | ____________ | _______________ | _______________ |
| 60 s | ____________ | _______________ | _______________ |
| 61 s | ____________ | _______________ | _______________ |

Ora apri `banco.py`: la funzione `entro_limite` riceve due parametri, il ciclo `for` ripete la prova, `return` restituisce il risultato e `print` lo mostra a schermo. Esegui i due comandi e compila la colonna **Prima**.

```text
python banco.py
python -m unittest -v test_banco test_limite
```

## 5. Cambia un solo operatore e riprova

Cerca `FAIL` nell’output (il rosso iniziale dimostra che il test rileva il difetto) e annota il nome del test e il caso che fallisce. Correggi un solo operatore nella riga con `return` e salva, lasciando invariati `test_banco.py` e `test_limite.py`. Ripeti entrambi i comandi e verifica il passaggio al verde, poi compila la colonna **Dopo**: quale dei tre risultati cambia?

Spiega perché la funzione deve usare il parametro `limite` anziché un numero fisso. Prevedi anche gli esiti per 31 secondi con limite 30 e per 90 secondi con limite 120, poi confrontali con il test aggiuntivo.

## 6. Calcola il tempo trascorso, poi controlla il risultato

Alle 10:00 UTC considera soltanto i primi cinque arrivi della slide 29 (oppure di `Inizia-qui.pdf`, p. 2). Conta ogni ID una sola volta, scarta i dati privi di temperatura e scegli la misura valida più recente. **Calcola a mano il tempo trascorso in secondi** prima di aprire il registro.

Chiudi e riapri il terminale in `M01`. Verifica il calcolo e riavvia il servizio senza guardare gli appunti, controlla `/health`, arresta con **Ctrl+C** e poi scambia i ruoli con il compagno. Usa i comandi qui sotto solo come riferimento.

```text
python avvio.py --ora
python servizio.py
```

Il primo comando verifica il tempo trascorso per il campione d’esempio; il secondo rimette il servizio in ascolto. Per E05 ipotizza una regola di freschezza distinta, da 0 a 120 secondi inclusi: che cosa cambia tra 120 e 121 secondi? In L2 concorderai la regola definitiva di M01 con il capoturno.

### Una sola consegna individuale, senza voto

Salva una copia personale di **primo-turno.md** fuori dalla cartella estratta (o del gruppo). Compila tutte e sette le voci: cartella di avvio, differenza tra file e processo, PID e risposte HTTP, arresto, modifica e test prima/dopo, i due picchi CPU e il tempo trascorso dalla misura, domanda per il capoturno.
