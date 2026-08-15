import subprocess
import os

project = r"C:\Users\shiva\.cline\data\workspaces\chat\Auto_job_applier_linkedIn"
log_file = os.path.join(project, "pip_install.log")
marker_file = os.path.join(project, "install_marker.txt")

# Remove old marker and log
for f in [marker_file, log_file]:
    if os.path.exists(f):
        os.remove(f)

venv_python = os.path.join(project, ".venv", "Scripts", "python.exe")
requirements = os.path.join(project, "requirements.txt")

# Write a batch script that does the work
batch_script = os.path.join(project, "run_install.bat")
with open(batch_script, "w") as f:
    f.write(f'''@echo off
cd /d "{project}"
{venv_python} -m pip install --upgrade pip > "{log_file}" 2>&1
{venv_python} -m pip install -r "{requirements}" >> "{log_file}" 2>&1
if %errorlevel% neq 0 (
    echo FAILED > "{marker_file}"
) else (
    echo DONE > "{marker_file}"
)
''')

# Start the batch script in a completely detached process
proc = subprocess.Popen(
    ["cmd", "/c", batch_script],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL,
    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
)
print(f"Installer started with PID {proc.pid}")
print(f"Log file: {log_file}")
print(f"Marker file: {marker_file}")