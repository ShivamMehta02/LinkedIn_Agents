import subprocess, os

project = r"C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn"
os.chdir(project)

proc = subprocess.Popen(
    [r"C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn\.venv\Scripts\python.exe", "app.py"],
    stdout=open(os.path.join(project, "run_panel.log"), "w"),
    stderr=subprocess.STDOUT,
    creationflags=0x08000000  # DETACHED_PROCESS
)
print("Panel started with PID:", proc.pid)
print("Log file: " + os.path.join(project, "run_panel.log"))
print("Open browser to: http://127.0.0.1:5000")