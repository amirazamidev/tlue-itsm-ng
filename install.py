import os,sys,shutil,json,hashlib,tempfile
from pathlib import Path
src=Path(__file__).resolve().parent
def digest(b):return hashlib.sha256(b).hexdigest()
def write(path,b):
 if b is None:
  path.unlink(missing_ok=True)
  return
 st=path.stat() if path.exists() else None
 with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
  f.write(b)
 tmp=Path(f.name)
 try:
  if st and hasattr(os,'chown'):os.chown(tmp,st.st_uid,st.st_gid)
  tmp.chmod(st.st_mode & 0o777 if st else 0o644)
  tmp.replace(path)
 finally:tmp.unlink(missing_ok=True)
def run(root,backup,mode):
 if mode=='restore':
  m=json.loads((backup/'manifest.json').read_text())
  for k,h in m.items():
   f=root/k
   if not f.exists() or digest(f.read_bytes())!=h:raise SystemExit('Changed since installation: '+k)
  for k in m:
   f=backup/k
   if f.exists():shutil.copy2(f,root/k)
   else:(root/k).unlink()
  backup.rename(backup.with_name('tlue-restored-'+str(os.stat(backup).st_mtime_ns)))
  print('Restored')
  return
 definitions=(root/'inc/define.php').read_text(encoding="utf-8")
 if not any(f"define('ITSM_VERSION', '{v}')" in definitions for v in ('2.1.11','2.1.12')):
  raise SystemExit('Expected ITSM-NG 2.1.11 or 2.1.12')
 changes={'locales/fa_IR.mo':(src/'fa_IR.mo').read_bytes(),'pics/tlue.png':(src/'logo.png').read_bytes(),'pics/tlue.css':(src/'tlue.css').read_bytes()}
 def patch(k,a,b):
  data=changes.get(k,(root/k).read_bytes())
  if data.count(a.encode())!=1:raise SystemExit('Unexpected source: '+k)
  changes[k]=data.replace(a.encode(),b.encode())
 tag='<link rel="stylesheet" href="{{root_doc}}/pics/tlue.css">'
 for k in ['templates/headers/header_login.twig','templates/base/head.twig']:patch(k,'</head>',tag+'\n</head>')
 patch('templates/headers/header_login.twig',"<html lang='fr'>",'<html lang="fa" dir="rtl">')
 patch('index.php','$twig_vars = [];',"Session::loadLanguage('fa_IR');\n$twig_vars = [];")
 patch('templates/index.twig','{{login_input_value}}','ورود')
 patch('templates/index.twig','aria-label="Login Form"','aria-label="ورود به سامانه طلوع"')
 patch('templates/index.twig',"<h1 id='logo_login'></h1>","<h1 id='logo_login'><span class='visually-hidden'>طلوع تکنولوژی</span></h1>")
 k='inc/html.class.php'
 patch(k,'echo "</head>',"""echo '<link rel="stylesheet" href="' . $CFG_GLPI['root_doc'] . '/pics/tlue.css">';
        echo "</head>""")
 patch(k,'echo "<html lang=',"""$tlueDir = $_SESSION['glpilanguage'] === 'fa_IR' ? ' dir=rtl' : '';
        echo "<html{$tlueDir} lang=""")
 if backup.exists():raise SystemExit('Backup exists. Restore first.')
 for k in changes:
  f=root/k
  if f.is_symlink() or root.resolve() not in f.resolve().parents or not f.parent.is_dir():raise SystemExit('Unexpected path: '+k)
  if k.startswith('pics/') and f.exists():raise SystemExit('File exists: '+k)
 if mode=='check':print('Compatible');return
 backup.mkdir(mode=0o700,parents=True)
 for k in changes:
  f=root/k
  if f.exists():
   (backup/k).parent.mkdir(parents=True,exist_ok=True)
   shutil.copy2(f,backup/k)
 (backup/'manifest.json').write_text(json.dumps({k:digest(b) for k,b in changes.items()}))
 done=[]
 try:
  for k,b in changes.items():write(root/k,b);done.append(k)
 except BaseException:
  for k in done:
   f=backup/k
   write(root/k,f.read_bytes() if f.exists() else None)
  raise
 print('Installed')
if __name__=='__main__':
 if len(sys.argv)!=2 or sys.argv[1] not in ('check','install','restore'):sys.exit('python3 install.py check|install|restore')
 run(Path('/usr/share/itsm-ng'),Path('/var/backups/tlue-itsm-ng'),sys.argv[1])
