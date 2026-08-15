import subprocess, os

project = r"C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn"
script = os.path.join(project, "setup_env.py")

# Clean up old markers
for name in ["chrome_marker.txt", "chrome_download.log"]:
    p = os.path.join(project, name)
    if os.path.exists(p):
        os.remove(p)

# Launch in background (detached)
proc = subprocess.Popen(
        [\"python\", \"chrome_setup.py\"],
    stdout=open(os.path.join(project, "chrome_download.log"), "w"),
    stderr=subprocess.STDOUT,
    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
    cwd=project,
)
print(f"Chrome download/install launched, PID={proc.pid}")
print("Check chrome_marker.txt for completion status")