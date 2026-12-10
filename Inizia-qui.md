# Il tuo primo turno

Estrai **UFS03-Aula-Laptop.zip** in una cartella in cui puoi salvare i file e apri **Aula.html** nel browser. Nella scheda **Motore M01** vota prima di mostrare gli arrivi: il display segna 68 °C, quale informazione ti manca per decidere?

## 1. Controlla la postazione

Apri PowerShell nella cartella di **Aula.html**. Usa `Get-Location` (o `pwd`) per verificare in quale cartella ti trovi e `Get-ChildItem` (o `ls`) per elencare i file. Il comando seguente verifica i programmi installati e i contatori del PC.

```text
.\Prepara-Aula.ps1
```

Per oggi bastano **Python 3.11 o successivo**, un browser e un editor di testo; Git e VS Code possono aspettare. Se il controllo propone `py -3` o `python3`, usalo al posto di `python` in ogni comando.

Se manca Python, avvisa il docente: solo se autorizzato, esegui `.\Prepara-Aula.ps1 -Installa`, poi riapri il terminale e ripeti il controllo. Se PowerShell blocca lo script `.ps1`, avvisa il docente: puoi comunque verificare `python --version` e svolgere gli esercizi Python, oppure usare il browser e la scheda su carta di p. 2 per poi recuperare la prova al PC.

## 2. Il portatile come nodo Edge (due registrazioni sullo stesso PC)

Sostituisci `PC07` con il tuo numero nel registro di classe GEOP (`PC01`–`PC29`). Resta nella cartella di **Aula.html** e avvia il sensore.

```text
python sensore_pc.py --id PC07
```

**Prima prova.** Dopo 5 secondi apri l’editor e attendi tutti e 15 i campioni. Nella scheda **Portatile** seleziona il nuovo file JSONL nella cartella `misure`. Annota il picco CPU, il numero del campione (o l’ora UTC) e la RAM allo stesso istante prima di caricare un altro file.

**Seconda prova.** Chiudi l’editor e ripeti il comando senza riaprirlo, quindi carica il nuovo file. Anche una differenza minima è un risultato valido: quali altri processi potrebbero aver influito?

| Prova | Picco CPU | Campione o ora UTC | RAM allo stesso istante |
| --- | --- | --- | --- |
| Con apertura | ________ % | ________________ | ________ % |
| Senza apertura | ________ % | ________________ | ________ % |

## 3. Passa al progetto alla slide 22

Esegui `cd M01` soltanto se non vedi già `avvio.py`. Per il microservizio (`/health`, `/info`, cambio porta `8766` in `config.json`) e i test segui **Lezione-01.pdf**. Prima di aprire `banco.py` prevedi gli esiti per `-1, 59, 60 e 61` secondi con intervallo `0..60` inclusi (`-1` = orologio disallineato), poi esegui il programma e i quattro test.

```text
python banco.py
python -m unittest -v test_banco test_limite
```

### Prima della consegna

Calcola il tempo trascorso sui primi cinque arrivi prima di usare `--ora`. Salva una copia personale di **primo-turno.md** fuori dalla cartella estratta (es. `PC07-primo-turno.md`), compila tutte e sette le voci, caricala nella [cartella Google Drive del corso](https://drive.google.com/drive/folders/1IlPJG0kiuEYAJv83W3JGE1YtFRrNaQP6?usp=sharing) e conserva sul PC i file della cartella `misure`.

# Il messaggio più recente

**Copri la tabella e tutto ciò che segue.** Sono le 10:00 UTC del 12 gennaio 2026 e sul display del motore M01 leggi 68 °C. Che cosa vuoi sapere prima di decidere? Confronta la tua domanda con quella del compagno.

## 1. Scopri una riga alla volta

Usa ogni ID una sola volta, scarta le righe prive di temperatura e ricorda che una misura precedente non sostituisce quella più recente. In **Esito** indica se accetti la riga o perché la escludi; in **Stato** scrivi l’ID che rimane sul display.

| Arrivo | ID | Ora UTC | Temperatura | Esito | Stato |
| --- | --- | --- | --- | --- | --- |
| 1 | E01 | 09:55 | 66,5 °C | ______________ | _______ |
| 2 | E02 | 09:56 | 68 °C | ______________ | _______ |
| 3 | E02 | 09:56 | 68 °C | ______________ | _______ |
| 4 | E03 | 09:54 | 52 °C | ______________ | _______ |
| 5 | E04 | 09:58 | Mancante | ______________ | _______ |

## 2. Fermati alle 10:00 UTC

Quale ID rimane dopo i primi cinque arrivi? Calcola a mano la differenza tra l’ora del controllo e l’ora della misura, e spiega perché una riga ricevuta dopo può contenere un dato più vecchio.

ID __________       Ora della misura __________       Tempo trascorso (s) __________

Per questo esercizio ipotizza una regola di freschezza per M01 da **0 a 120 secondi inclusi**. Chiederesti una nuova misura? Perché? In L2 discuterai questa regola con il capoturno.

## 3. Scambiatevi i ruoli e ricevete E05

Alle 10:01 UTC arriva E05, misurato alle 10:01: la temperatura è ancora 68 °C e il carico è al 94%. Che cosa è cambiato? Ripeti il calcolo ai due orari indicati.

| Ora UTC | Tempo trascorso (s) | Usi la misura? Motiva la risposta. |
| --- | --- | --- |
| 10:03:00 | ____________ | _________________________________ |
| 10:03:01 | ____________ | _________________________________ |

### Controllo al computer

Dopo il calcolo confronta le risposte con la scheda **Motore M01** in `Aula.html`. Se hai lavorato su carta, mostra il foglio al docente e concorda quando ripetere personalmente alla tastiera l’avvio del servizio e i test.
