import subprocess, os
project = r"C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn"
batch = os.path.join(project, "chrome_install.bat")
proc = subprocess.Popen(
    ["cmd", "/c", batch],
    stdout=open(os.path.join(project, "chrome_install.log"), "w"),
    stderr=subprocess.STDOUT,
    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
    cwd=project,
)
print("Chrome install launched, PID=" + str(proc.pid))
print("Check chrome_install_marker.txt for results")