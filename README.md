# Retro95 3.0 per Windows

Retro95 è un ambiente desktop simulato, eseguito come applicazione su Windows. Non è un sistema operativo autonomo e non sostituisce Windows.

## Funzioni interne
- Desktop rétro, menu Start e barra delle applicazioni
- Blocco note interno con salvataggio nella cartella dati Retro95
- Calcolatrice interna
- Campo minato
- Paint interno
- Esplora file virtuale: gestisce solo i file dentro `Retro95_Data`, senza aprire Esplora file di Windows
- Browser interno testuale: non avvia Edge o Chrome. I siti moderni potrebbero non essere visualizzati completamente
- Cestino dimostrativo

## Caricamento e compilazione
Carica tutto il contenuto dello ZIP nella cartella principale del repository GitHub, mantenendo `.github/workflows/build-windows.yml`.

Apri Actions > Build Retro95 for Windows > Run workflow. Al termine scarica l'artifact `Retro95-Windows-Portable` ed estrailo per trovare `Retro95.exe`.

## Dati
I documenti creati in Retro95 vengono salvati in `Retro95_Data` nella cartella utente di Windows. Non vengono aperti con programmi esterni.
