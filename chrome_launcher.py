import subprocess
import os

project = r"C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn"

# Clean up old markers
for name in ["chrome_marker.txt", "chrome_download.log"]:
    p = os.path.join(project, name)
    if os.path.exists(p):
        os.remove(p)

# Launch Chrome download/install in background (detached)
proc = subprocess.Popen(
    ["python", "chrome_setup.py"],
    stdout=open(os.path.join(project, "chrome_download.log"), "w"),
    stderr=subprocess.STDOUT,
    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
    cwd=project,
)
print("Chrome download/install launched, PID=" + str(proc.pid))
print("Check chrome_marker.txt for completion status")