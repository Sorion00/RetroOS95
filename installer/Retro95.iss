[Setup]
AppId={{A7A2B21E-95A0-4C1A-9D95-RETRO9500001}
AppName=Retro95
AppVersion=2.1
DefaultDirName={autopf}\Retro95
DefaultGroupName=Retro95
OutputDir=..\dist
OutputBaseFilename=Retro95-Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Files]
Source: "..\dist\Retro95\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Retro95"; Filename: "{app}\Retro95.exe"
Name: "{autodesktop}\Retro95"; Filename: "{app}\Retro95.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Crea un collegamento sul desktop"; GroupDescription: "Opzioni aggiuntive:"
