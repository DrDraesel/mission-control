import subprocess, os
exe = os.path.expandvars(r"%LOCALAPPDATA%\Temp\beutl\beutl-setup.exe")
dst = os.path.expandvars(r"%LOCALAPPDATA%\Programs\Beutl")
print("exe:", exe, os.path.exists(exe))
try:
    p = subprocess.run([exe, "/S", f"/D={dst}"], timeout=300)
    print("returncode:", p.returncode)
except subprocess.TimeoutExpired:
    print("TIMEOUT (installer may be running interactively)")
print("exists:", os.path.isdir(dst))
for root in [dst, os.path.expandvars(r"%LOCALAPPDATA%\Programs")]:
    if os.path.isdir(root):
        print(root, "->", sorted(os.listdir(root))[:15])
