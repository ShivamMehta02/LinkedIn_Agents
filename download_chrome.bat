@echo off
cd /d "C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn"
echo Downloading Chrome installer...
curl -L -o ChromeSetup.exe https://dl.google.com/chrome/install/ChromeSetup.exe
if %errorlevel% neq 0 (echo DOWNLOAD_FAILED > "C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn\chrome_marker.txt") else (echo DOWNLOAD_DONE >> "C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn\chrome_marker.txt")
echo Installing Chrome...
ChromeSetup.exe /silent --system-level
if %errorlevel% neq 0 (echo INSTALL_FAILED >> "C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn\chrome_marker.txt") else (echo INSTALL_DONE >> "C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn\chrome_marker.txt")
