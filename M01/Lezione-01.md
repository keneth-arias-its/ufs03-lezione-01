# Dal file al microservizio Edge

Estrai **UFS03-Aula-Laptop.zip** in una cartella scrivibile. Apri **Inizia-qui.pdf** e resta nella cartella di **Aula.html** per il voto iniziale e la telemetria del nodo Edge. Ti servono Python 3.11 o successivo, un editor di testo e un browser.

## 1. Esplora il nodo locale (12-Factor)

Alla slide 22, in PowerShell, usa `Get-Location` (o `pwd`) e `Get-ChildItem` (o `ls`) per verificare in quale cartella ti trovi. Dalla cartella di `Aula.html` entra nel progetto con `cd M01` (se vedi già `avvio.py`, sei già nella cartella giusta). Aprila nell’editor e attiva la visualizzazione delle estensioni dei file (in Windows 11: *Esplora file → Visualizza → Mostra → Estensioni nomi file*).

| File in M01 | Ruolo | Che cosa verifichi? |
| --- | --- | --- |
| servizio.py / avvio.py | Codice applicativo | Resta invariato tra PC, Edge e Cloud. |
| config.json | Configurazione esterna | Dove cambi la porta senza toccare il codice? |
| dati/eventi.jsonl | Buffer locale (JSONL) | Quale motore è indicato in `asset_id`? |
| dati/turno.log | Flusso eventi del turno | Cita un’anomalia con il suo orario. |

## 2. Avvia il primo programma

Esegui un comando per volta. Se il controllo iniziale propone `py -3` o `python3`, usalo al posto di `python` in ogni comando, compresi i test.

```text
python --version
python avvio.py
```

Il programma legge una misura di esempio di M01 e termina. Qual è la differenza tra un file sul disco e un processo? In quale livello (**Campo OT · Edge · Cloud**) opera oggi il tuo portatile?

## 3. Microservizio Edge, probe e cambio porta

```text
python servizio.py
```

Avvia il servizio, annota il **PID** e cercalo in **Gestione attività** (`Ctrl+Shift+Esc` → *Dettagli*). Prova ad avviare una **seconda istanza** in un altro terminale: osserva il blocco sulla porta `8765` occupata.

Nel browser apri `http://127.0.0.1:8765/health` (*liveness probe*, `200`), `http://127.0.0.1:8765/info` (configurazione esposta, `200`) e `http://127.0.0.1:8765/heath` (`404`). Ricorda che `127.0.0.1` è il loopback locale: il servizio è raggiungibile solo dal tuo PC, non in LAN né dal Cloud.

### Configurazione 12-Factor e arresto

1. Premi **Ctrl+C** nel terminale e verifica in Gestione attività che il PID di `python.exe` scompaia (ricaricando `/health` non ricevi risposta HTTP).
2. Cambia `porta` in `config.json` da `8765` a `8766` **senza toccare `servizio.py`**, riavvia il servizio e apri `http://127.0.0.1:8766/info`. Poi arresta con **Ctrl+C** e ripristina `8765`.

# Regola Edge verificata e mappa OT · Edge · Cloud

## 4. Prevedi i due confini prima di aprire il file

Sul nodo Edge la regola di prova accetta un tempo trascorso **da 0 a 60 secondi inclusi**. Un valore negativo (`-1 s`) indica un orologio disallineato (*timestamp futuro*) e va rifiutato. Prima di aprire `banco.py`, compila la colonna **Atteso** e motiva i casi `-1 s` e `60 s`.

| Ritardo | Atteso | Prima della modifica | Dopo la modifica |
| --- | --- | --- | --- |
| -1 s | ____________ | _______________ | _______________ |
| 59 s | ____________ | _______________ | _______________ |
| 60 s | ____________ | _______________ | _______________ |
| 61 s | ____________ | _______________ | _______________ |

Ora apri `banco.py`, esegui entrambi i comandi e compila la colonna **Prima**.

```text
python banco.py
python -m unittest -v test_banco test_limite
```

## 5. Correggi entrambi i confini (Rosso → Verde)

Osserva i **3 FAIL** iniziali (il rosso dimostra che i test rilevano entrambi i difetti: `60 s` escluso e `-1 s` accettato). Aggiorna la riga `return` in `banco.py` per controllare sia `0` sia il parametro `limite`, lasciando invariati `test_banco.py` e `test_limite.py`. Ripeti entrambi i comandi, verifica i **4/4 test verdi** e compila **Dopo**.

Spiega perché la funzione deve usare il parametro `limite` anziché un numero fisso e prevedi gli esiti di `(31, 30)`, `(90, 120)` e `(-1, 30)` verificati da `test_limite.py`.

## 6. Tempo trascorso, riavvio e matrice OT · Edge · Cloud

Alle 10:00 UTC considera i primi cinque arrivi della slide 35 (o di `Inizia-qui.pdf`, p. 2). Conta ogni ID una sola volta, scarta i dati privi di temperatura e scegli la misura valida più recente. **Calcola a mano il tempo trascorso in secondi** prima di aprire il registro.

Chiudi e riapri il terminale in `M01`. Verifica il calcolo e riavvia il servizio senza appunti (`avvio.py --ora`, `servizio.py`, `/health`, `/info`, **Ctrl+C**), poi scambia i ruoli.

```text
python avvio.py --ora
python servizio.py
```

In squadra (slide 39) colloca le funzioni di M01 tra **Campo (OT)**, **Edge (fabbrica)** e **Cloud (remoto)** motivando latenza, continuità offline, protocollo (HTTP vs MQTT) e costi.

### Una sola consegna individuale, senza voto

Salva una copia personale di **primo-turno.md** fuori dalla cartella estratta (es. `PC07-primo-turno.md`), compila tutte e sette le voci (inclusa la prova sulla porta `8766`, i 4 casi di `banco.py` e una scelta motivata della matrice OT · Edge · Cloud) e caricala nella [cartella Google Drive delle consegne](https://drive.google.com/drive/folders/1IlPJG0kiuEYAJv83W3JGE1YtFRrNaQP6?usp=sharing).
