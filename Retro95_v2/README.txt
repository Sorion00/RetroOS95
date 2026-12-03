RETRO95 2.0
===========

Un'applicazione desktop per Windows ispirata all'aspetto di Windows 95.
Non è un sistema operativo autonomo.

NOVITÀ
- Internet reale: inserisci un sito o una ricerca. Retro95 la apre nel browser
  predefinito del PC, usando la normale connessione Internet del computer.
  Per scelta di compatibilità, le pagine web non vengono visualizzate dentro
  Retro95: si aprono in Chrome, Edge, Firefox o nel browser predefinito.
- Paint per disegnare
- Campo minato giocabile
- Esplora file per aprire cartelle
- Blocco note con apertura e salvataggio file
- Calcolatrice
- Menu Start e Cestino dimostrativo

CREARE L'APP E L'INSTALLER
1. Su Windows installa Python 3 da https://www.python.org/ (attiva Add Python to PATH).
2. Installa Inno Setup 6 da https://jrsoftware.org/isinfo.php.
3. Estrai tutto lo ZIP in una cartella.
4. Avvia build_windows.bat.
5. Se Inno Setup non viene trovato automaticamente, apri installer\Retro95.iss
   con Inno Setup Compiler e premi Compile.
6. Il file di installazione sarà dist\Retro95-Setup.exe.

REQUISITI
- Windows 10 o 11
- Python 3 solo per generare il programma
- Una connessione Internet e un browser installato per la funzione Internet

FILE PRINCIPALI
- main.py: codice sorgente
- build_windows.bat: compilazione automatica
- installer\Retro95.iss: script per il setup .exe
