import urllib.request
import os
import subprocess

project = os.path.dirname(os.path.abspath(__file__))
os.chdir(project)

url = "https://dl.google.com/chrome/install/ChromeStandaloneSetup64.exe"
installer = os.path.join(project, "ChromeSetup.exe")
marker = os.path.join(project, "chrome_marker.txt")

print("Downloading Chrome installer from:", url)
try:
    urllib.request.urlretrieve(url, installer)
    size = os.path.getsize(installer)
    print(f"Download complete: {size} bytes")
    if size < 10000:
        print("Download may have failed (file too small)")
        with open(marker, "w") as f:
            f.write("FAILED_DOWNLOAD")
    else:
        print("Installing Chrome silently...")
        result = subprocess.run([installer, "/silent", "--install"], capture_output=True, text=True, timeout=180)
        print("Install return code:", result.returncode)
        
        chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        if os.path.exists(chrome_path):
            print("Chrome installed successfully at:", chrome_path)
            with open(marker, "w") as f:
                f.write("DONE")
        else:
            print("Chrome not found at default location after install")
            with open(marker, "w") as f:
                f.write("FAILED_INSTALL")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
    with open(marker, "w") as f:
        f.write("FAILED: " + str(e))