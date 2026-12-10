# UFS 03 · Lezione 01
## Fondamenti IT, Edge e Cloud

**Il motore M01 segna 68 °C. Ti basta questo numero per decidere?** Nelle quattro ore di laboratorio trasformerai il portatile in un nodo Edge locale, configurerai un microservizio HTTP (principio 12-Factor), correggerai una regola di freschezza su due confini in Python e progetterai la distribuzione delle funzioni di M01 tra Campo (OT), Edge e Cloud.

**[Scarica il kit per la classe · UFS03-Aula-Laptop.zip](https://github.com/keneth-arias-its/ufs03-lezione-01/releases/latest/download/UFS03-Aula-Laptop.zip)**

Estrai l’intero archivio ZIP in una cartella in cui puoi salvare i file. Apri **[Inizia-qui.pdf](Inizia-qui.pdf)** e poi fai doppio clic su **Aula.html** nella cartella estratta. Nella scheda *Motore M01* scegli quale informazione chiederesti al capoturno, tenendo nascosti gli arrivi fino alla slide 35.

Ti servono **Windows, PowerShell, Python 3.11 o successivo, un browser e un editor di testo**. Per la prima lezione, una volta scaricato il kit, puoi lavorare completamente offline, senza account, Git, Docker né pacchetti Python aggiuntivi.

## Materiali

| Per fare cosa | PDF | Versione testuale |
| --- | --- | --- |
| Iniziare e registrare CPU e RAM | [Guida e attività su carta](Inizia-qui.pdf) | [Inizia qui](Inizia-qui.md) |
| Seguire la lezione | [43 slide](docs/Slide.pdf) | [Testo, tabelle e descrizioni](docs/Slide.md) |
| Eseguire i sei passaggi | [Dispensa](M01/Lezione-01.pdf) | [Dispensa con comandi copiabili](M01/Lezione-01.md) |
| Verificare che cosa sai fare | [Test compilabile, 8 quesiti](docs/Test.pdf) | [Test in testo semplice](docs/Test.md) |
| Recuperare da casa (assenti) | — | [Guida autonoma Windows + autoverifica](Recupero-Assenti.md) |

Il test non ha voto: svolgilo man mano durante le attività. Per compilare il PDF, scaricalo e aprilo in un lettore che consente di salvare i moduli.

## Il percorso in aula

| Slide | Dove lavori | Che cosa raccogli |
| --- | --- | --- |
| 1–15 | Cartella di `Aula.html` | Presentazione M01/UI, primo voto, PowerShell vs Bash (`pwd`/`ls`), file/processo, mappa OT · Edge · Cloud e JSON/NoSQL |
| 16–21 | Scheda *Portatile* (nodo Edge) | Due registrazioni JSONL con il tuo numero GEOP (`PC01`–`PC29`, buffer locale *store-and-forward*) e anatomia `sensore_pc.py` |
| 22–29 | Cartella `M01` e browser | `avvio.py` (slide 22–23), `servizio.py` (slide 24–25), PID in Gestione attività, `/health`, `/info`, `/heath`, porta `8766` in `config.json`, doppia istanza e **Ctrl+C** |
| 30–34 | `M01/banco.py` | Previsione su `-1, 59, 60, 61 s` prima di aprire il file e passaggio da rosso a verde (4/4 test) |
| 35–41 | Scheda *Motore M01* e terminale | Tempo trascorso sui primi 5 arrivi, prova di riavvio, matrice OT · Edge · Cloud, consegna e recap L1 |
| 42–43 | Appendice assenti e ripasso | Troubleshooting Windows in autonomia e glossario lampo dei termini L1 |

### Controlla la postazione

Apri PowerShell nella cartella che contiene `Aula.html` ed esegui un comando per volta.

```powershell
Get-Location
Get-ChildItem
.\Prepara-Aula.ps1
```

Questo controllo non installa nulla. Se ti suggerisce `py -3` o `python3`, usalo al posto di `python` in tutti i comandi, compresi il sensore e i test. Se mancano Git o VS Code, puoi proseguire con Python e l’editor già presente sul PC. Per eventuali installazioni segui le indicazioni del docente.

### Prova la modifica

Alla slide 22 entra in `M01` con `cd M01` (se vedi già `avvio.py`, sei già nella cartella giusta). Segui la [dispensa](M01/Lezione-01.md) per avviare e arrestare il servizio.

Alla slide 30 prevedi gli esiti per `-1, 59, 60 e 61` secondi (intervallo `0..60` inclusi: `-1` indica un orologio disallineato) **prima di aprire il file**, poi esegui entrambi i comandi.

```powershell
python banco.py
python -m unittest -v test_banco test_limite
```

I primi tre fallimenti sono intenzionali (rosso): correggi la riga `return` in `banco.py` per controllare entrambi i confini (`0` e `limite`), salva e ripeti entrambe le prove. Alla fine devono passare tutti e quattro i test (verde). `test_limite.py` verifica anche `(31, 30)`, `(90, 120)` e `(-1, 30)`. Lascia invariati i file di test.

### Se qualcosa si blocca

- **Lo script PowerShell è bloccato.** Annota il messaggio e avvisa il docente. Se il blocco riguarda solo gli script `.ps1`, puoi comunque verificare `python --version` e svolgere gli esercizi Python; in alternativa usa la seconda pagina di [Inizia qui](Inizia-qui.pdf) e recupera la prova al PC.
- **Python non trova il file.** Esegui `Get-ChildItem`: `sensore_pc.py` si trova accanto ad `Aula.html`, mentre `servizio.py` è dentro `M01`.
- **Il grafico non si apre.** Nella scheda *Portatile* seleziona un file generato in `misure`: i file in `M01/dati` appartengono al motore simulato.
- **Vedi un 404 inatteso.** Controlla il percorso richiesto nella riga del terminale (`/health`, `/info` e `/favicon.ico` rispondono `200`).
- **Dopo Ctrl+C il servizio risponde ancora.** Controlla il PID e verifica se il servizio è rimasto aperto in un altro terminale. Arresta solo i tuoi processi.

## Che cosa consegnare

Salva una copia personale di **[primo-turno.md](M01/primo-turno.md)** fuori dalla cartella estratta (es. `PC07-primo-turno.md` con il tuo numero GEOP `PC01`–`PC29`). Compila tutte e sette le voci con le tue osservazioni e caricala nella **[cartella Google Drive delle consegne](https://drive.google.com/drive/folders/1IlPJG0kiuEYAJv83W3JGE1YtFRrNaQP6?usp=sharing)**. Conserva sul PC le registrazioni in `misure` e il test compilato, evitando di pubblicarli su GitHub.

### Se eri assente

Segui la **[Guida per il recupero da casa](Recupero-Assenti.md)** (~60 minuti su Windows, con troubleshooting e autoverifica a spoiler progressivi) e carica `primo-turno.md` nella **[cartella Google Drive](https://drive.google.com/drive/folders/1IlPJG0kiuEYAJv83W3JGE1YtFRrNaQP6?usp=sharing)** prima della Lezione 2.

ITS Angelo Rizzoli · AIRA · UFS 03, parte 2 · Keneth Arias · 2026–27
