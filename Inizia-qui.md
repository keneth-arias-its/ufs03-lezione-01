# Il tuo primo turno

Estrai **UFS03-Aula-Laptop.zip** in una cartella in cui puoi scrivere. Apri **Aula.html** nel browser. In **Motore M01** vota prima di rivelare gli arrivi. Il display segna 68 °C. Quale informazione ti manca per decidere?

## 1. Controlla la postazione

Apri PowerShell nella cartella di **Aula.html**. Usa `Get-Location` per verificare la posizione e `Get-ChildItem` per elencare i file. Il comando seguente controlla i programmi e i contatori del PC.

```text
.\Prepara-Aula.ps1
```

Per oggi bastano **Python 3.11 o successivo**, un browser e un editor. Git e VS Code possono aspettare. Se il controllo propone `py -3` o `python3`, usalo al posto di `python` in ogni comando.

Se manca Python, chiedi al docente. Solo se autorizzato, esegui `.\Prepara-Aula.ps1 -Installa` e riapri il terminale per ripetere il controllo. Se lo script è bloccato, usa il browser o la scheda su carta e concorda il recupero al PC.

## 2. Confronta due registrazioni sullo stesso PC

Sostituisci `PC07` con il codice del banco. Resta accanto ad **Aula.html** e avvia il sensore.

```text
python sensore_pc.py --id PC07
```

**Prima prova.** Dopo 5 secondi apri l’editor. Attendi 15 campioni. In **Portatile** scegli il nuovo file JSONL da `misure`. Annota il picco CPU e il numero del campione o l’ora UTC prima di caricare un altro file.

**Seconda prova.** Chiudi l’editor e ripeti il comando senza riaprirlo. Carica il nuovo file. Uno scarto minimo è un risultato valido. Quali altri processi potrebbero aver influito?

| Prova | Picco CPU | Campione o ora UTC | RAM allo stesso istante |
| --- | --- | --- | --- |
| Con apertura | ________ % | ________________ | ________ % |
| Senza apertura | ________ % | ________________ | ________ % |

## 3. Passa al progetto alla slide 18

Esegui `cd M01` solo se non vedi già `avvio.py`. Per il servizio e i test segui **Lezione-01.pdf**. Prima di aprire `banco.py` prevedi gli esiti per 59, 60 e 61 secondi con limite 60 incluso. Poi esegui il programma e i tre test.

```text
python banco.py
python -m unittest -v test_banco test_limite
```

### Prima della consegna

Calcola l’età sui primi cinque arrivi prima di usare `--ora`. Salva una copia personale di **primo-turno.md** fuori dalla cartella del gruppo. Compila le sette voci e tieni sul PC i file della cartella `misure`.

# Il messaggio più recente

**Copri la tabella e tutto ciò che segue.** Sono le 10:00 UTC del 12 gennaio 2026. Vedi 68 °C sul display del motore M01. Che cosa vuoi sapere prima di decidere? Confronta la tua domanda con quella del compagno.

## 1. Scopri un arrivo alla volta

Usa ogni ID una sola volta. Scarta una riga senza temperatura. Una misura precedente non sostituisce la più recente. In **Esito** indica se accetti la riga o perché la escludi. In **Stato** scrivi l’ID che rimane sul display.

| Arrivo | ID | Ora UTC | Temperatura | Esito | Stato |
| --- | --- | --- | --- | --- | --- |
| 1 | E01 | 09:55 | 66,5 °C | ______________ | _______ |
| 2 | E02 | 09:56 | 68 °C | ______________ | _______ |
| 3 | E02 | 09:56 | 68 °C | ______________ | _______ |
| 4 | E03 | 09:54 | 52 °C | ______________ | _______ |
| 5 | E04 | 09:58 | Mancante | ______________ | _______ |

## 2. Fermati alle 10:00 UTC

Quale ID rimane dopo i primi cinque arrivi? Calcola a mano la differenza tra l’ora di controllo e l’ora della misura. Spiega perché una riga ricevuta dopo può contenere un dato più vecchio.

ID __________       Ora della misura __________       Età in secondi __________

Per questo esercizio ipotizza di poter usare una lettura di M01 da **0 a 120 secondi inclusi**. Chiederesti una nuova misura? Perché? In L2 discuterai questa regola con il capoturno.

## 3. Scambiatevi i ruoli e ricevete E05

Alle 10:01 UTC arriva E05, misurato alle 10:01. La temperatura è ancora 68 °C e il carico è del 94%. Che cosa è cambiato? Ripeti il calcolo ai due orari indicati.

| Ora UTC | Età in secondi | Usi la misura? Motiva la risposta. |
| --- | --- | --- |
| 10:03:00 | ____________ | _________________________________ |
| 10:03:01 | ____________ | _________________________________ |

### Controllo al computer

Dopo il calcolo confronta le risposte con **Motore M01** in Aula.html. Se hai lavorato su carta, mostra il foglio e concorda quando ripetere personalmente l’avvio del servizio e i test alla tastiera.
