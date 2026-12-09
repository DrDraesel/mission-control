import subprocess, sys, os
exe = os.path.expandvars(r"%LOCALAPPDATA%\Temp\os43\OpenShot-v4.3.0-x86_64.exe")
dst = os.path.expandvars(r"%LOCALAPPDATA%\Programs\OpenShot43")
print("exe:", exe, os.path.exists(exe))
try:
    p = subprocess.run([exe, "/S", f"/D={dst}"], timeout=240)
    print("returncode:", p.returncode)
except subprocess.TimeoutExpired:
    print("TIMEOUT")
print("exists:", os.path.isdir(dst))
if os.path.isdir(dst):
    print(sorted(os.listdir(dst))[:25])
