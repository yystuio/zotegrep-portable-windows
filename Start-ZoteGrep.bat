@echo off
setlocal
set "ZOTEGREP_HOME=%~dp0data"
if not exist "%ZOTEGREP_HOME%" mkdir "%ZOTEGREP_HOME%"
if exist "%USERPROFILE%\Zotero\storage" set "ZOTEGREP_ZOTERO_STORAGE=%USERPROFILE%\Zotero\storage"

netstat -an | findstr ":21824" >nul
if %errorlevel%==0 goto RUNNING

start "ZoteGrep Server" "%~dp0zotegrep.exe" serve --no-browser --port 21824
timeout /t 4 >nul

:RUNNING
start "" http://localhost:21824
echo ZoteGrep is running at http://localhost:21824
echo Close the "ZoteGrep Server" window to stop it.
