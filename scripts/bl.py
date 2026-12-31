"""Isolated Blender launcher. ALWAYS start background Blender through this file:
python bl.py SCRIPT.py [--blend file.blend] [script options]
A plain `blender -b` (above all with --factory-startup) syncs the user's extension folder and deletes the Python
packages of every extension that is not enabled in the saved preferences, e.g. the Higgsfield add-on."""
import os, sys, glob, subprocess, tempfile, shutil
here = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:]
if not a: sys.exit(__doc__)
script = a.pop(0); script = script if os.path.exists(script) else os.path.join(here, script)
blend = []
if '--blend' in a:
    i = a.index('--blend'); blend = [os.path.abspath(a[i + 1])]; del a[i:i + 2]
exe = os.environ.get('BLENDER_EXE') or next(iter(sorted(glob.glob(r'C:\Program Files\Blender Foundation\Blender *\blender.exe'), key=lambda p: [int(x) for x in p.split('Blender ')[-1].split('\\')[0].split('.')], reverse=True)), None) or shutil.which('blender')
if not exe: sys.exit('STOP: Blender not found, set BLENDER_EXE')
iso = tempfile.mkdtemp(prefix='studded_blender_'); env = dict(os.environ, BLENDER_USER_RESOURCES=iso)
try: r = subprocess.run([exe, '-b', '--factory-startup', '--disable-autoexec', *blend, '-P', os.path.abspath(script), '--', *a], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace')
finally: shutil.rmtree(iso, ignore_errors=True)
noise = ('Blender 5', 'Read blend', 'Fra:', 'Saved:', 'Time:', 'Blender quit', 'Info:', 'FBX export', 'FBX import', 'FBX version')
print('\n'.join(l for l in r.stdout.splitlines() if l.strip() and not l.startswith(noise))); sys.exit(r.returncode)
