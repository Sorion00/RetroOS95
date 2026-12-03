# Retro95 per PC

Applicazione desktop Windows ispirata a Windows 95. Non è un sistema operativo autonomo.

## Funzioni
- Desktop rétro con menu Start e barra delle applicazioni
- Blocco note con apertura e salvataggio di file di testo
- Calcolatrice
- Campo minato
- Paint con disegno tramite mouse
- Esplora file (apre le cartelle di Windows)
- Internet (apre il browser predefinito)
- Cestino dimostrativo e finestra Informazioni

## Caricamento su GitHub
1. Estrai lo ZIP.
2. Carica **tutto il contenuto** nella cartella principale del repository.
3. Mantieni la cartella nascosta `.github/workflows`.
4. Conferma con `Commit changes`.

## Creare EXE e Setup
1. Apri la scheda **Actions** su GitHub.
2. Seleziona **Build Retro95 for Windows**.
3. Premi **Run workflow** (oppure attendi l'avvio automatico dopo il caricamento).
4. Quando il workflow termina, apri la sua pagina e scarica:
   - `Retro95-Windows-Portable` per la versione senza installazione;
   - `Retro95-Windows-Setup` per il file `Retro95-Setup.exe`.

## Creazione locale (Windows)
Installa Python 3 e Inno Setup 6, poi esegui `build_windows.bat` per creare la cartella `dist/Retro95`.
Per generare l'installer, compila `installer/Retro95.iss` con Inno Setup.

Nota: la funzione Internet apre il browser predefinito di Windows; non è un browser incorporato.
