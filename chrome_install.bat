@echo off
echo Running Chrome installer...
"C:\Users\shiva\AppData\Local\Temp\ChromeSetup2.exe" --silent --install
if %errorlevel% neq 0 (
    echo INSTALL_FAILED > chrome_install_marker.txt
) else (
    echo INSTALL_DONE > chrome_install_marker.txt
)
echo Done
if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" echo CHROME_FOUND_PROGRAMFILES >> chrome_install_marker.txt
if exist "C:\Users\shiva\AppData\Local\Google\Chrome\Application\chrome.exe" echo CHROME_FOUND_APPDATA >> chrome_install_marker.txt