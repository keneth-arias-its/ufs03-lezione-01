# Recupero da casa · Lezione 01 (per chi era assente)

Hai saltato la prima lezione? Nessun problema: puoi recuperarla interamente **da solo su Windows in circa 60 minuti** usando questo repository e le [43 slide in PDF](docs/Slide.pdf). Non ha voto: serve per arrivare pronto alla Lezione 2.

- **Dove consegnare a fine lavoro:** carica la tua copia compilata di `primo-turno.md` (rinominata ad esempio `PC07-primo-turno.md` con il tuo numero GEOP `PC01`–`PC29`) nella **[cartella Google Drive delle consegne](https://drive.google.com/drive/folders/1IlPJG0kiuEYAJv83W3JGE1YtFRrNaQP6?usp=sharing)** prima della Lezione 2.
- **Ripasso consigliato da UFS03-Parte1 (10 min):** `06 · Industrial IIoT` (pp. 5, 44, 56) e `09 · Big Data e Analytics` (pp. 16–22, 35–36).

---

## Percorso passo-passo (modalità da solo)

### 1. Prepara la cartella e controlla Windows (10 min · Slide 1–12)
1. Scarica [UFS03-Aula-Laptop.zip](https://github.com/keneth-arias-its/ufs03-lezione-01/releases/latest/download/UFS03-Aula-Laptop.zip).
2. Prima di estrarlo, fai clic destro sullo ZIP → **Proprietà** → spunta **Annulla blocco** (se presente) → **Applica**, poi estrai l'intera cartella in un percorso scrivibile (es. `Documenti\UFS03-L1`).
3. Apri **Aula.html** nel browser: nella scheda **Motore M01** scegli il tuo voto prima di premere *Mostra i primi 5 arrivi*.
4. Apri PowerShell nella cartella di `Aula.html` (scrivi `powershell` nella barra degli indirizzi di Esplora file + Invio), verifica con `pwd` e `ls`, poi esegui `.\Prepara-Aula.ps1`.
   - Se manca Python 3.11+, installalo da [python.org](https://www.python.org/downloads/) spuntando **Add Python to PATH** (oppure usa `py -3` se lo script lo suggerisce).

### 2. Il portatile come nodo Edge e JSON/NoSQL (15 min · Slide 13–20)
1. Leggi le Slide 13–15 (nodo locale, livelli **Campo OT · Edge · Cloud**, formato **JSON / JSONL** e database NoSQL).
2. Chiudi l'editor, sostituisci `PC07` con il tuo numero GEOP (`PC01`–`PC29`) ed esegui:
   ```powershell
   python sensore_pc.py --id PC07
   ```
   Dopo 5 secondi apri l'editor e attendi i 15 campioni. Carica il file generato in `misure/` nella scheda **Portatile** di `Aula.html` e annota il picco CPU.
3. Chiudi l'editor, rifai la seconda prova senza riaprirlo e confronta i due picchi. Dai un'occhiata a `sensore_pc.py` con la Slide 17.

### 3. Microservizio Edge e configurazione 12-Factor (15 min · Slide 21–29)
1. Entra nel progetto con `cd M01` ed esegui `python avvio.py` (guarda Slide 23 per capire le 16 righe dello script).
2. Avvia il microservizio con `python servizio.py` (guarda Slide 25) e lascia il terminale aperto:
   - Annota il **PID** e cercalo in **Gestione attività** (`Ctrl+Shift+Esc` → *Dettagli* → `python.exe`).
   - Prova ad avviare una seconda istanza in un secondo terminale: verifica che venga bloccata (`WinError 10048`).
   - Apri nel browser: `http://127.0.0.1:8765/health`, `http://127.0.0.1:8765/info` e `http://127.0.0.1:8765/heath`.
3. **Prova 12-Factor:** ferma il server con **Ctrl+C**, cambia `"porta": 8765` in `8766` dentro `M01/config.json` senza toccare codice Python, riavvia `python servizio.py`, verifica `http://127.0.0.1:8766/info`, poi ferma e ripristina `8765`.
4. Ricarica `/health` a servizio spento e confronta la differenza tra `404` e processo fermo.

### 4. Correggi i due confini in `banco.py` (10 min · Slide 30–34)
1. Prima di aprire `M01/banco.py`, scrivi su carta/appunti il risultato atteso per `-1, 59, 60, 61` s (regola Edge `0..60` inclusi; `-1` = orologio disallineato).
2. Esegui:
   ```powershell
   python banco.py
   python -m unittest -v test_banco test_limite
   ```
   Osserva i **3 test falliti su 4** (rosso).
3. Modifica la sola riga `return` in `M01/banco.py` (senza toccare i file di test) e ripeti i comandi fino a ottenere **4/4 test verdi (`OK`)**.

### 5. Arrivi `E01..E05`, matrice OT/Edge/Cloud e consegna (10 min · Slide 35–41)
1. Calcola a mano sui primi 5 arrivi (Slide 35) quale misura completa è la più recente alle 10:00 UTC e quanti secondi sono trascorsi; poi verifica con `python avvio.py --ora` e con *Mostra i primi 5 arrivi* in `Aula.html`.
2. Compila una copia personale di `M01/primo-turno.md` (salvata fuori dalla cartella estratta, es. `PC07-primo-turno.md`), aggiungi la tua domanda per il capoturno e caricala nella **[cartella Google Drive delle consegne](https://drive.google.com/drive/folders/1IlPJG0kiuEYAJv83W3JGE1YtFRrNaQP6?usp=sharing)**.

---

## Troubleshooting rapido su Windows

| Problema | Causa probabile | Soluzione |
| --- | --- | --- |
| PowerShell blocca `.\Prepara-Aula.ps1` | File scaricato da internet / `ExecutionPolicy` | Clic destro sullo ZIP → *Proprietà → Annulla blocco* prima di estrarre, oppure salta lo script e lancia `python --version`. |
| `python` non trovato o apre lo Store | PATH mancante | Usa `py -3` al posto di `python`, oppure installa Python 3.11+ spuntando *Add Python to PATH*. |
| `FileNotFoundError` su `avvio.py` o `config.json` | Cartella sbagliata nel terminale | Controlla con `pwd` e `ls`, poi esegui `cd M01`. |
| `Avvio non riuscito: [WinError 10048]` | Porta `8765` già occupata | Chiudi l'altro terminale in cui gira `servizio.py` o termina `python.exe` da *Gestione attività*. |

---

## Autoverifica (apri gli spoiler solo dopo aver provato!)

<details>
<summary>1. Output attesi di servizio.py (/health, /info, /heath, porta 8766)</summary>

- `GET http://127.0.0.1:8765/health` → **HTTP 200** `{"servizio": "attivo"}`
- `GET http://127.0.0.1:8765/info` → **HTTP 200** `{"stazione": "M01", "porta": 8765, "livello": "edge-locale"}`
- `GET http://127.0.0.1:8765/heath` → **HTTP 404** `{"errore": "percorso non trovato"}`
- `GET http://127.0.0.1:8766/info` (dopo modifica di `config.json` e riavvio) → **HTTP 200** con `"porta": 8766`
- Dopo **Ctrl+C**, `/health` non dà alcun codice HTTP: il browser segnala connessione rifiutata perché il processo non è più in ascolto.

</details>

<details>
<summary>2. Indizi progressivi e soluzione per M01/banco.py</summary>

- **Indizio 1:** controlla entrambi gli estremi della regola `0..60` inclusi. Con `secondi < limite`, `60` viene scartato (ma dovrebbe essere `True`) e `-1` viene accettato (ma dovrebbe essere `False`).
- **Indizio 2:** in Python puoi scrivere un confronto concatenato usando il parametro `limite` (non il numero fisso `60`), così passano anche i casi `(31, 30)`, `(90, 120)` e `(-1, 30)` di `test_limite.py`.
- **Soluzione finale:** `return 0 <= secondi <= limite` → eseguendo `python -m unittest -v test_banco test_limite` devi leggere `Ran 4 tests ... OK`.

</details>

<details>
<summary>3. Risultati attesi sugli arrivi E01..E04 e su E05</summary>

- Esiti dei primi 5 arrivi: **E01** valido, **E02** valido, **E02** duplicato (scartato), **E03** ritardo (più vecchio di E02, non sostituisce lo stato), **E04** scarto (temperatura mancante).
- Alle **10:00 UTC** sul display resta **E02** delle `09:56` → tempo trascorso **240 s** (`python avvio.py --ora`).
- Con regola ipotetica `0..120 s` inclusi su **E05** (`10:01:00 UTC`): alle `10:03:00` sono trascorsi **120 s** (utilizzabile), alle `10:03:01` sono trascorsi **121 s** (scaduta).

</details>
