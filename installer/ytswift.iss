; YTswift installer (Inno Setup 6)
; Build:  ISCC.exe /DAppVersion=1.0.0 installer\ytswift.iss
; Needs a release build in target\release and libmpv-2.dll in third_party\mpv.

#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif
#define AppName "YTswift"
#define AppExe "ytswift.exe"
#define Root ".."

[Setup]
AppId={{8E4C2D9A-7B3F-4F21-9C4D-1A5E6F7B8C90}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher=Muhammad Yousuf
AppPublisherURL=https://github.com/MYousufSoomro/YTswift
AppSupportURL=https://github.com/MYousufSoomro/YTswift/issues
AppUpdatesURL=https://github.com/MYousufSoomro/YTswift/releases
; per-user install: no admin prompt, and the in-app updater can replace files
PrivilegesRequired=lowest
DefaultDirName={localappdata}\Programs\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
DisableDirPage=auto
OutputDir={#Root}\dist
OutputBaseFilename=YTswift-{#AppVersion}-setup
SetupIconFile={#Root}\assets\ytswift.ico
UninstallDisplayIcon={app}\{#AppExe}
UninstallDisplayName={#AppName}
Uninstallable=not IsPortableUpdate
CreateUninstallRegKey=not IsPortableUpdate
LicenseFile={#Root}\LICENSE
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
CloseApplications=yes
RestartApplications=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "{#Root}\target\release\{#AppExe}"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#Root}\third_party\mpv\libmpv-2.dll"; DestDir: "{app}"; Flags: ignoreversion
; Khronos Vulkan loader, used only when Windows has no vulkan-1.dll (see src/player/mpv.rs)
Source: "{#Root}\third_party\vulkan\vulkan-1.dll"; DestDir: "{app}\vulkan"; Flags: ignoreversion
Source: "{#Root}\third_party\vulkan\LICENSE.txt"; DestDir: "{app}\vulkan"; Flags: ignoreversion
Source: "{#Root}\LICENSE"; DestDir: "{app}"; DestName: "LICENSE.txt"; Flags: ignoreversion
Source: "{#Root}\README.md"; DestDir: "{app}"; Flags: ignoreversion; Check: IsPortableUpdate

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExe}"; Check: not IsPortableUpdate
Name: "{group}\Uninstall {#AppName}"; Filename: "{uninstallexe}"; Check: not IsPortableUpdate
Name: "{userdesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon; Check: not IsPortableUpdate

[Registry]
; ytswift:// links (used by the browser userscript) open the app
Root: HKCU; Subkey: "Software\Classes\ytswift"; ValueType: string; ValueName: ""; ValueData: "URL:YTswift"; Flags: uninsdeletekey; Check: not IsPortableUpdate
Root: HKCU; Subkey: "Software\Classes\ytswift"; ValueType: string; ValueName: "URL Protocol"; ValueData: ""; Check: not IsPortableUpdate
Root: HKCU; Subkey: "Software\Classes\ytswift\DefaultIcon"; ValueType: string; ValueName: ""; ValueData: "{app}\{#AppExe},0"; Check: not IsPortableUpdate
Root: HKCU; Subkey: "Software\Classes\ytswift\shell\open\command"; ValueType: string; ValueName: ""; ValueData: """{app}\{#AppExe}"" ""%1"""; Check: not IsPortableUpdate

[Run]
; also runs after a silent in-app update, so the app comes back by itself
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall runascurrentuser

[UninstallDelete]
Type: filesandordirs; Name: "{app}"

[Code]
function IsPortableUpdate: Boolean;
begin
  Result := ExpandConstant('{param:PORTABLEUPDATE|0}') = '1';
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  AppDir: String;
begin
  Result := '';
  if not IsPortableUpdate then
    Exit;

  AppDir := AddBackslash(ExpandConstant('{app}'));
  if (ExpandConstant('{param:DIR|}') = '') or
     not FileExists(AppDir + '{#AppExe}') or
     not FileExists(AppDir + 'libmpv-2.dll') or
     (not FileExists(AppDir + 'ytswift.portable') and not FileExists(AppDir + 'README.md')) then
    Result := 'Select the folder containing your extracted YTswift portable copy.';
end;
