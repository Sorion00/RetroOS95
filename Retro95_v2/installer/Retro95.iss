#define AppName "Retro95"
#define AppVersion "2.0"
#define AppExeName "Retro95.exe"

[Setup]
AppId={{8E2B72C4-5E19-4D47-8B68-950000000002}
AppName={#AppName}
AppVersion={#AppVersion}
DefaultDirName={autopf}\Retro95
DefaultGroupName=Retro95
OutputDir=..\dist
OutputBaseFilename=Retro95-Setup
Compression=lzma
SolidCompression=yes
WizardStyle=classic
UninstallDisplayIcon={app}\{#AppExeName}

[Files]
Source: "..\dist\Retro95.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Retro95"; Filename: "{app}\{#AppExeName}"
Name: "{autodesktop}\Retro95"; Filename: "{app}\{#AppExeName}"

[Run]
Filename: "{app}\{#AppExeName}"; Description: "Avvia Retro95"; Flags: postinstall nowait skipifsilent
