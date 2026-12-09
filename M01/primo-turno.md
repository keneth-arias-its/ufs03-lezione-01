# Il mio primo turno

Salva una copia personale di questo file fuori dalla cartella estratta (o dalla cartella del gruppo). Compila tutte e sette le voci e consegna al docente soltanto questa copia. Conserva i file della cartella `misure` sul tuo PC.

1. **Cartella di avvio e nodo Edge**

   Da quale cartella hai avviato il servizio? Che differenza c’è tra un file sul disco e un processo, e in quale livello (Campo OT · Edge · Cloud) opera oggi il tuo portatile?

2. **Microservizio, PID e cambio porta 12-Factor**

   Quali sono il PID (verificato anche in Gestione attività) e le risposte HTTP di `/health`, `/info` e `/heath`? Che cosa è successo avviando una seconda istanza sulla stessa porta e cambiando la porta a `8766` in `config.json`?

3. **Dopo Ctrl+C**

   Che cosa succede al PID e a `/health` dopo **Ctrl+C**? Come distingui un processo fermo da un percorso errato (`404`)?

4. **Regola Edge sui due confini (`banco.py`)**

   Quali test fallivano prima della modifica e per quali coppie di valori? Riporta la riga `return` corretta, gli esiti per `-1, 59, 60 e 61` secondi prima e dopo e il risultato finale dei quattro test. Che cosa verificano `(31, 30)`, `(90, 120)` e `(-1, 30)`?

5. **Le misure del nodo Edge e di M01**

   Indica i due picchi CPU con il relativo numero di campione (o l’ora UTC). Per M01 scrivi l’ID scelto tra i primi cinque arrivi, l’ora della misura e il calcolo del tempo trascorso fino alle 10:00 UTC.

6. **Scelta architetturale OT · Edge · Cloud**

   Dove eseguirai l’inferenza ML in turno (Edge o Cloud) e dove il buffer locale dei dati? Motiva su latenza, continuità offline e protocollo (HTTP vs MQTT).

7. **Domanda al capoturno**

   Che cosa chiedi al capoturno in L2 per stabilire quando una lettura è ancora utilizzabile?
