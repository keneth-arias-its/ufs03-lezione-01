# Dal file al servizio

Estrai **UFS03-Aula-Laptop.zip**. Apri **Inizia-qui.pdf** e resta nella cartella di **Aula.html** per il voto e il sensore. Ti servono Python 3.11 o successivo, un editor e un browser.

## 1. Trova il progetto

Alla slide 18, in PowerShell, usa `Get-Location` e `Get-ChildItem` per controllare dove sei. Dalla cartella di Aula.html entra con `cd M01`. Se vedi già `avvio.py`, sei nel posto giusto. Apri questa cartella nell’editor e mostra le estensioni dei file.

| File in M01 | Contenuto | Che cosa cerchi? |
| --- | --- | --- |
| avvio.py | Codice Python | Dove cambieresti le istruzioni? |
| config.json | Configurazione | Quale numero cambieresti per la porta? |
| dati/eventi.jsonl | Misure del motore | Quale motore identifica asset_id? |
| dati/turno.log | Registro di esempio | Cita un’anomalia con il suo orario. |

## 2. Avvia il primo programma

Esegui una riga per volta. Se il controllo propone `py -3` o `python3`, usalo al posto di `python` in ogni comando, anche per i test.

```text
python --version
python avvio.py
```

Il programma mostra un campione di M01 e termina. Qual è la differenza tra un file sul disco e un processo? Che cosa fanno CPU e RAM mentre il programma è attivo?

## 3. Lascia il servizio in ascolto

```text
python servizio.py
```

Avvia una sola istanza. Annota il PID del processo e la porta. Lascia il terminale aperto. Nel browser visita `http://127.0.0.1:8765/health`. Il browser è il client, 127.0.0.1 indica il tuo PC e 8765 è la porta del servizio.

Cambia solo il percorso in `/heath`, senza la lettera «l». Per ogni prova annota la risposta e il codice vicino a `GET /health` o `GET /heath`. Ignora le righe per `/favicon.ico`.

### Percorso errato o processo fermo?

Premi **Ctrl+C** nel terminale e ricarica `/health`. Hai ricevuto una risposta HTTP? Se il servizio risponde ancora, controlla il PID e cerca un’altra istanza nei tuoi terminali. Ferma solo i tuoi processi.

# La prima modifica verificata

## 4. Prevedi il risultato a file chiuso

Il banco accetta ritardi non negativi fino a **60 secondi inclusi**. Prima di aprire `banco.py`, scrivi `True` o `False` nella colonna **Atteso**. Motiva la risposta per il caso di 60 secondi.

| Ritardo | Atteso | Prima della modifica | Dopo la modifica |
| --- | --- | --- | --- |
| 59 s | ____________ | _______________ | _______________ |
| 60 s | ____________ | _______________ | _______________ |
| 61 s | ____________ | _______________ | _______________ |

Ora apri `banco.py`. La funzione `entro_limite` riceve due parametri. Il ciclo `for` ripete la prova. `return` restituisce il risultato e `print` lo mostra. Esegui i due comandi e compila **Prima**.

```text
python banco.py
python -m unittest -v test_banco test_limite
```

## 5. Cambia un solo operatore e riprova

Cerca `FAIL` e annota il nome del test e il caso che fallisce. Cambia un solo operatore nella riga con `return` e salva. Lascia invariati `test_banco.py` e `test_limite.py`. Ripeti entrambi i comandi e compila **Dopo**. Quale dei tre risultati cambia?

Spiega perché la funzione deve usare il parametro `limite`. Prevedi anche gli esiti di 31 secondi con limite 30 e di 90 secondi con limite 120. Confrontali con il test aggiuntivo.

## 6. Calcola l’età, poi controlla il risultato

Alle 10:00 UTC considera solo i primi cinque arrivi della slide 29 o di Inizia-qui.pdf, p. 2. Conta ogni ID una volta, scarta i dati senza temperatura e scegli la misura con l’ora più recente. **Calcola a mano la sua età in secondi** prima di aprire il registro.

Riapri il terminale in M01. Verifica il calcolo e riavvia il servizio senza guardare gli appunti. Controlla `/health`, arresta con **Ctrl+C** e scambia i ruoli. Usa queste righe solo come aiuto.

```text
python avvio.py --ora
python servizio.py
```

Il primo comando controlla il campione scelto per l’esempio. Il secondo resta in ascolto. Per E05 ipotizza una regola distinta, da 0 a 120 secondi inclusi. Che cosa cambia fra 120 e 121? In L2 concorderai la regola di M01 con il capoturno.

### Una sola consegna individuale, senza voto

Salva una copia di **primo-turno.md** fuori dalla cartella del gruppo. Compila le sette voci con cartella di avvio, differenza tra file e processo, PID e richieste, arresto, modifica e test prima e dopo, picco CPU ed età della misura, domanda per il capoturno.
