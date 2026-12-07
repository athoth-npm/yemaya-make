@echo off
REM install.bat — enregistre ce Make/ dans la config yemaya ([make] home).
REM Usage : install.bat   (depuis la racine du repo cloné)
REM YEMAYA_HOME (env) permet de cibler une home yemaya non par défaut.
setlocal
set "ROOT=%~dp0"
if "%ROOT:~-1%"=="\" set "ROOT=%ROOT:~0,-1%"
if not exist "%ROOT%\Makefile" (
    echo install.bat : Makefile introuvable - lance ce script depuis la racine du repo Make.
    exit /b 1
)
if "%YEMAYA_HOME%"=="" (set "CFG=%USERPROFILE%\.yemaya\config.toml") else (set "CFG=%YEMAYA_HOME%\config.toml")
powershell -NoProfile -ExecutionPolicy Bypass -Command "$cfg='%CFG%';$root='%ROOT%';$h='home = ' + [char]34 + $root + [char]34;$dir=Split-Path $cfg;if(-not(Test-Path $dir)){New-Item -ItemType Directory -Path $dir -Force|Out-Null};if(-not(Test-Path $cfg)){New-Item -ItemType File -Path $cfg -Force|Out-Null};$t=Get-Content $cfg;$d=$false;$o=@();foreach($l in $t){if($l -eq '[make]'){$d=$true;$o+=@('[make]',$h)}elseif($d -and $l -match '^\s*home\s*='){}else{$o+=$l}};if(-not($t -match '(?m)^\[make\]')){if($t){$o+='' };$o+=@('[make]',$h)};$o|Set-Content $cfg"
if errorlevel 1 (
    echo install.bat : echec de l'ecriture de la config.
    exit /b 1
)
echo OK : config yemaya a jour -^> %CFG%
echo      [make] home = "%ROOT%"
echo yemaya utilisera ce Make/ pour tous les builds c-master.
exit /b 0
