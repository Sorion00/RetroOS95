# Retro95 Android

Progetto Android nativo in Java, con interfaccia ispirata a Windows 95.

## Interfaccia ottimizzata per telefono
- Schermata iniziale a schede in griglia a due colonne con aree touch ampie
- Barra inferiore persistente con Start e orologio
- Finestre dimensionate in base allo schermo e contenuti scorrevoli
- Area Paint utilizzabile con le dita

## Funzioni incluse
- Desktop verde acqua, icone e menu Start
- Blocco note con salvataggio in un file `.txt`
- Calcolatrice con operazioni base
- Campo minato semplificato 5×5
- Paint con disegno touch e cancellazione
- Esplora file tramite selettore documenti Android
- Internet: apre indirizzi e ricerche nel browser installato

> Retro95 è un'app di simulazione/nostalgia: non sostituisce Android e non è un vero sistema operativo.

## Come ottenere l'APK senza compilare sul telefono
1. Crea un repository GitHub e carica tutti i file di questa cartella.
2. Apri la scheda **Actions** del repository.
3. Seleziona **Build Retro95 APK** e premi **Run workflow** (oppure fai un push sul branch `main`).
4. Al termine apri l'esecuzione completata e scarica l'artifact **Retro95-Android-APK**.
5. Estrai lo ZIP dell'artifact: troverai `app-debug.apk`.
6. Trasferisci l'APK sul telefono Android e aprilo per installarlo. Android potrebbe chiedere di autorizzare l'installazione da quella sorgente.

## Requisiti di compilazione
- JDK 17
- Android Gradle Plugin 8.7.3
- Gradle 8.9
- Android SDK Platform 35

Il progetto non contiene chiavi di firma: il workflow produce un APK debug, adatto a installazione e prova personale.
