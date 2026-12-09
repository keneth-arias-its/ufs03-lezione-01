# UFS 03 · Lezione 01
## Fondamenti IT e sviluppo software

**Il motore M01 segna 68 °C. Ti basta questo numero per decidere?** Nelle quattro ore di laboratorio misurerai il carico del portatile, avvierai un servizio locale e correggerai un confronto in Python. Alla fine tornerai al display per motivare la tua decisione.

**[Scarica il kit per la classe · UFS03-Aula-Laptop.zip](https://github.com/keneth-arias-its/ufs03-lezione-01/releases/latest/download/UFS03-Aula-Laptop.zip)**

Estrai l’intero archivio ZIP in una cartella in cui puoi salvare i file. Apri **[Inizia-qui.pdf](Inizia-qui.pdf)** e poi fai doppio clic su **Aula.html** nella cartella estratta. Nella scheda *Motore M01* scegli quale informazione chiederesti al capoturno, tenendo nascosti gli arrivi fino alla slide 29.

Ti servono **Windows, PowerShell, Python 3.11 o successivo, un browser e un editor di testo**. Per la prima lezione, una volta scaricato il kit, puoi lavorare completamente offline, senza account, Git, Docker né pacchetti Python aggiuntivi.

## Materiali

| Per fare cosa | PDF | Versione testuale |
| --- | --- | --- |
| Iniziare e registrare CPU e RAM | [Guida e attività su carta](Inizia-qui.pdf) | [Inizia qui](Inizia-qui.md) |
| Seguire la lezione | [34 slide](docs/Slide.pdf) | [Testo, tabelle e descrizioni](docs/Slide.md) |
| Eseguire i sei passaggi | [Dispensa](M01/Lezione-01.pdf) | [Dispensa con comandi copiabili](M01/Lezione-01.md) |
| Verificare che cosa sai fare | [Test compilabile, 8 quesiti](docs/Test.pdf) | [Test in testo semplice](docs/Test.md) |

Il test non ha voto: svolgilo man mano durante le attività. Per compilare il PDF, scaricalo e aprilo in un lettore che consente di salvare i moduli.

## Il percorso in aula

| Slide | Dove lavori | Che cosa raccogli |
| --- | --- | --- |
| 1–12 | Cartella di `Aula.html` | Primo voto e differenza tra file e processo |
| 13–17 | Scheda *Portatile* | Due registrazioni sullo stesso PC (annota il primo picco CPU prima di aprire il secondo file) |
| 18–23 | Cartella `M01` e browser | PID, porta, richieste a `/health` e `/heath` ed esito dopo **Ctrl+C** |
| 24–28 | `M01/banco.py` | Previsione prima di aprire il file e risultati prima e dopo la modifica |
| 29–34 | Scheda *Motore M01* e terminale | Tempo trascorso calcolato sui primi cinque arrivi, prova di riavvio e domanda al capoturno |

### Controlla la postazione

Apri PowerShell nella cartella che contiene `Aula.html` ed esegui un comando per volta.

```powershell
Get-Location
Get-ChildItem
.\Prepara-Aula.ps1
```

Questo controllo non installa nulla. Se ti suggerisce `py -3` o `python3`, usalo al posto di `python` in tutti i comandi, compresi il sensore e i test. Se mancano Git o VS Code, puoi proseguire con Python e l’editor già presente sul PC. Per eventuali installazioni segui le indicazioni del docente.

### Prova la modifica

Alla slide 18 entra in `M01` con `cd M01` (se vedi già `avvio.py`, sei già nella cartella giusta). Segui la [dispensa](M01/Lezione-01.md) per avviare e arrestare il servizio.

Alla slide 24 prevedi gli esiti per 59, 60 e 61 secondi **prima di aprire il file**, poi esegui entrambi i comandi.

```powershell
python banco.py
python -m unittest -v test_banco test_limite
```

Il primo fallimento è intenzionale: correggi un solo operatore in `banco.py`, salva e ripeti entrambe le prove. Alla fine devono passare tutti e tre i test. Il test aggiuntivo verifica anche 31 secondi con limite 30 e 90 secondi con limite 120. Lascia invariati i file di test.

### Se qualcosa si blocca

- **Lo script PowerShell è bloccato.** Annota il messaggio e avvisa il docente. Se il blocco riguarda solo gli script `.ps1`, puoi comunque verificare `python --version` e svolgere gli esercizi Python; in alternativa usa la seconda pagina di [Inizia qui](Inizia-qui.pdf) e recupera la prova al PC.
- **Python non trova il file.** Esegui `Get-ChildItem`: `sensore_pc.py` si trova accanto ad `Aula.html`, mentre `servizio.py` è dentro `M01`.
- **Il grafico non si apre.** Nella scheda *Portatile* seleziona un file generato in `misure`: i file in `M01/dati` appartengono al motore simulato.
- **Vedi un 404 inatteso.** Controlla il percorso richiesto nella riga del terminale: il browser può richiedere automaticamente anche `/favicon.ico`.
- **Dopo Ctrl+C il servizio risponde ancora.** Controlla il PID e verifica se il servizio è rimasto aperto in un altro terminale. Arresta solo i tuoi processi.

## Che cosa consegnare

Salva una copia personale di **[primo-turno.md](M01/primo-turno.md)** fuori dalla cartella estratta (o dalla cartella del gruppo). Compila tutte e sette le voci con le tue osservazioni e consegna al docente soltanto quella copia. Conserva sul PC le registrazioni in `misure` e il test compilato, evitando di pubblicarli su GitHub.

La lettura online della [seconda definizione di `publish_changes`](https://github.com/keneth-arias-its/devops-intro/blob/4b26d86409c36a19ef3b65e95c6f26fec549d0cb/app/main.py#L164-L190) (slide 33) è facoltativa e di sola lettura: non occorre eseguire il codice.

ITS Angelo Rizzoli · AIRA · UFS 03, parte 2 · Keneth Arias · 2026–27
