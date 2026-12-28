; Installer di OpenChatMix (Inno Setup 6). Lo compila installer\build.ps1, che passa la versione:
;   ISCC /DAppVersion=4.2.2-itafork /DFileVersion=4.2.2.0 installer\OpenChatMix.iss
#if !defined(AppVersion) || !defined(FileVersion)
  #error Passa la versione con /DAppVersion e /DFileVersion
#endif

[Setup]
AppId={{6B0E2C1D-6E0B-4C57-9C35-3E0F5B7A9D42}
AppName=OpenChatMix
AppVersion={#AppVersion}
AppVerName=OpenChatMix {#AppVersion}
AppPublisher=vinciraia99 (fork italiano di Swiftlyx/OpenChatMix)
AppPublisherURL=https://github.com/vinciraia99/OpenChatMix-ITA
AppSupportURL=https://github.com/vinciraia99/OpenChatMix-ITA/issues
AppUpdatesURL=https://github.com/vinciraia99/OpenChatMix-ITA/releases
VersionInfoVersion={#FileVersion}
VersionInfoTextVersion={#AppVersion}
; Per utente, senza diritti di amministratore: cosi' anche gli aggiornamenti integrati non li chiedono.
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog commandline
DefaultDirName={autopf}\OpenChatMix
DisableProgramGroupPage=yes
; Le opzioni non si ricordano: la rimozione di SteelSeries GG non deve riproporsi gia' attiva a ogni aggiornamento.
UsePreviousTasks=no
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
LicenseFile=..\LICENSE
SetupIconFile=..\assets\OpenChatMix.ico
UninstallDisplayIcon={app}\OpenChatMix.exe
WizardStyle=modern
Compression=lzma2/max
SolidCompression=yes
; Il mutex dell'app in esecuzione (src\main.cpp): il setup chiede di chiuderla prima di continuare.
AppMutex=Local\OpenChatMix.Instance
OutputDir=..\dist
OutputBaseFilename=OpenChatMix-{#AppVersion}-Setup

[Languages]
Name: "it"; MessagesFile: "compiler:Languages\Italian.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "uk"; MessagesFile: "compiler:Languages\Ukrainian.isl"

[CustomMessages]
it.CompApp=OpenChatMix
it.CompInfoScreen=Info Screen: musica, meteo e sensori sullo schermo del GameDAC
it.CompMqtt=MQTT: stato delle cuffie per Home Assistant
en.CompApp=OpenChatMix
en.CompInfoScreen=Info Screen: music, weather and sensors on the GameDAC screen
en.CompMqtt=MQTT: the headset's status for Home Assistant
uk.CompApp=OpenChatMix
uk.CompInfoScreen=Info Screen: музика, погода й датчики на екрані GameDAC
uk.CompMqtt=MQTT: стан гарнітури для Home Assistant
it.GgGroup=SteelSeries GG:
it.Gg=Rimuovi SteelSeries GG con il suo disinstallatore (si apre alla fine e chiede conferma)
it.GgFailed=OpenChatMix è installato, ma il disinstallatore di SteelSeries GG non si è aperto.%n%nPuoi rimuoverlo da Impostazioni > App > App installate.
en.GgGroup=SteelSeries GG:
en.Gg=Remove SteelSeries GG with its own uninstaller (opens at the end and asks to confirm)
en.GgFailed=OpenChatMix is installed, but the SteelSeries GG uninstaller did not open.%n%nYou can remove it from Settings > Apps > Installed apps.
uk.GgGroup=SteelSeries GG:
uk.Gg=Видалити SteelSeries GG його власним деінсталятором (відкриється в кінці й запитає підтвердження)
uk.GgFailed=OpenChatMix встановлено, але деінсталятор SteelSeries GG не відкрився.%n%nЙого можна видалити в Параметри > Програми > Інстальовані програми.
; I cavi si scaricano dal sito: la licenza di VB-CABLE non permette di installarli da un altro setup.
it.Cables=Apri il sito dei cavi audio virtuali (per l'equalizzatore di Gioco e Chat e per il microfono)
en.Cables=Open the virtual audio cables website (for the Game and Chat equalizer and the microphone)
uk.Cables=Відкрити сайт віртуальних аудіокабелів (для еквалайзера гри й чату та мікрофона)
it.TypeStandard=Installazione standard
it.TypeCustom=Installazione personalizzata
en.TypeStandard=Standard installation
en.TypeCustom=Custom installation
uk.TypeStandard=Стандартне встановлення
uk.TypeCustom=Вибіркове встановлення

[Types]
Name: "standard"; Description: "{cm:TypeStandard}"
Name: "custom"; Description: "{cm:TypeCustom}"; Flags: iscustom

[Components]
Name: "app"; Description: "{cm:CompApp}"; Types: standard custom; Flags: fixed
Name: "infoscreen"; Description: "{cm:CompInfoScreen}"
Name: "mqtt"; Description: "{cm:CompMqtt}"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "steelseries"; Description: "{cm:Gg}"; GroupDescription: "{cm:GgGroup}"; Flags: unchecked; Check: GgInstalled

[Files]
Source: "..\build\OpenChatMix.exe"; DestDir: "{app}"; Components: app; Flags: ignoreversion
Source: "..\build\infoscreen\OpenChatMix-InfoScreen.exe"; DestDir: "{app}"; Components: infoscreen; Flags: ignoreversion
Source: "..\build\mqtt\OpenChatMix-MQTT.exe"; DestDir: "{app}"; Components: mqtt; Flags: ignoreversion
Source: "..\LICENSE"; DestDir: "{app}"; Components: app; Flags: ignoreversion
Source: "..\THIRD_PARTY_NOTICES.md"; DestDir: "{app}"; Components: app; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\OpenChatMix"; Filename: "{app}\OpenChatMix.exe"
Name: "{autodesktop}\OpenChatMix"; Filename: "{app}\OpenChatMix.exe"; Tasks: desktopicon

[Run]
; Installazione per tutti gli utenti: chi installa puo' scrivere in questa cartella, cosi' l'aggiornamento integrato
; (src\updater.cpp) non chiede i diritti di amministratore. Solo il suo account, non tutti gli utenti del PC.
Filename: "{sys}\icacls.exe"; Parameters: """{app}"" /grant ""{%USERDOMAIN}\{username}:(OI)(CI)M"" /Q"; Flags: runhidden; Check: IsAdminInstallMode
Filename: "{app}\OpenChatMix.exe"; Description: "{cm:LaunchProgram,OpenChatMix}"; Flags: nowait postinstall skipifsilent runasoriginaluser
Filename: "https://vb-audio.com/Cable/"; Description: "{cm:Cables}"; Flags: nowait postinstall skipifsilent shellexec unchecked

[UninstallDelete]
; Resti dell'aggiornamento integrato (src\updater.cpp).
Type: files; Name: "{app}\OpenChatMix.exe.old"
Type: files; Name: "{app}\OpenChatMix.exe.new"

[Code]
const
  RunKey = 'Software\Microsoft\Windows\CurrentVersion\Run';
  GgKey = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\SteelSeries GG';

{ Il disinstallatore ufficiale, dalla parte del registro scrivibile solo dagli amministratori; vuoto se GG non c'e'. }
function GgUninstaller: String;
begin
  Result := '';
  if not RegQueryStringValue(HKLM64, GgKey, 'UninstallString', Result) then
    RegQueryStringValue(HKLM32, GgKey, 'UninstallString', Result);
  Result := RemoveQuotes(Trim(Result));
  if (Result <> '') and not FileExists(Result) then
    Result := '';
end;

function GgInstalled: Boolean;
begin
  Result := GgUninstaller <> '';
end;

{ Dopo la pagina finale: si apre la finestra di SteelSeries, dove l'utente conferma o annulla. }
procedure CurStepChanged(CurStep: TSetupStep);
var
  Exe: String;
  Code: Integer;
begin
  if (CurStep <> ssDone) or not WizardIsTaskSelected('steelseries') then
    Exit;
  Exe := GgUninstaller;
  if Exe = '' then
    Exit;
  if ShellExec('', Exe, '', ExtractFileDir(Exe), SW_SHOWNORMAL, ewNoWait, Code) then
    Log('SteelSeries GG: disinstallatore aperto')
  else begin
    Log('SteelSeries GG: ' + SysErrorMessage(Code));
    SuppressibleMsgBox(CustomMessage('GgFailed'), mbError, MB_OK, IDOK);
  end;
end;

{ OpenChatMix si registra da solo per l'avvio con Windows: la voce va tolta, ma solo se punta a questa copia. }
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  Command: String;
begin
  if (CurUninstallStep = usUninstall) and
     RegQueryStringValue(HKEY_CURRENT_USER, RunKey, 'OpenChatMix', Command) and
     (Pos(Lowercase(ExpandConstant('{app}\OpenChatMix.exe')), Lowercase(Command)) > 0) then
    RegDeleteValue(HKEY_CURRENT_USER, RunKey, 'OpenChatMix');
end;
