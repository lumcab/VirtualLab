"""Importación inicial desde VirtualLab-3.0. Ejecutar solo para repetir la migración;
reemplaza las copias de lecciones interactivas, nunca el proyecto original.
"""
from construir import ROOT,AREAS,TEMAS,nav,trail
from pathlib import Path
import re,posixpath
SRC=ROOT.parent/'VirtualLab-3.0'
mapping={t['origen']:t['ruta'] for t in TEMAS if 'origen' in t}
for t in TEMAS:
 if 'origen' not in t: continue
 old=t['origen']; dest=t['ruta']; a=AREAS[t['area']]
 text=(SRC/old).read_text()
 def convert(m):
  quote,url=m.group(1),m.group(2)
  if url.startswith(('http:', 'https:', '//', '#','data:','mailto:','javascript:')): return m.group(0)
  if not re.search(r'\.(?:html|css|js|png|jpg|jpeg|ico|svg)(?:[#?].*)?$',url,re.I): return m.group(0)
  file,sep,frag=url.partition('#'); file,querysep,query=file.partition('?')
  resolved=posixpath.normpath(posixpath.join(posixpath.dirname(old),file))
  if resolved in mapping: target=mapping[resolved]
  elif resolved=='index.html': target='index.html'
  elif resolved.endswith('/index.html'): target=t['area']+'/index.html'; frag='etapa-'+str(t['bloque']+1) if '/periodo' in resolved else ''; sep='#' if frag else ''
  else: target=resolved
  target=posixpath.relpath(target,posixpath.dirname(dest))
  return quote+target+(querysep+query if querysep else '')+(sep+frag if sep else '')+quote
 text=re.sub(r'''(["'])([^"'\s<>]+)\1''',convert,text)
 text=re.sub(r'<nav class="v2-nav">.*?</nav>',nav('../',t['area']).replace('</header>','<div class="nav-right"></div></header>'),text,count=1,flags=re.S)
 # Retirar navegación secuencial heredada (anterior/siguiente se genera con el catálogo).
 start=text.find('<div class="v2-page-nav">')
 if start>=0:
  depth=0
  for m in re.finditer(r'<div\b[^>]*>|</div\s*>',text[start:]):
   depth+=-1 if m.group(0).startswith('</') else 1
   if depth==0:
    text=text[:start]+text[start+m.end():];break
 for name in ['Matemáticas 6°','Geometría 6°','Física 10°','Física 11°']:
  text=text.replace(name,a['nombre'] if name=='Matemáticas 6°' else name.split(' ')[0])
 text=re.sub(r'\bPer[íi]odo\s+[1-4]\b',a['bloques'][t['bloque']],text,flags=re.I)
 text=re.sub(r'Grado\s*(?:6|10|11)[°º]?',a['nombre'],text,flags=re.I)
 text=text.replace('VirtualLab 3.0','VirtualLab')
 text=text.replace('</head>','<link rel="stylesheet" href="../css/rutas.css">\n</head>')
 text=re.sub(r'<body([^>]*)>',lambda m:'<body'+(re.sub(r'class="([^"]*)"',r'class="\1 vl-migrated"',m.group(1)) if 'class=' in m.group(1) else m.group(1)+' class="vl-migrated"')+'>',text,count=1)
 text=text.replace('</header>','</header><a class="vl-route-return" href="index.html#etapa-'+str(t['bloque']+1)+'">Ver ruta de '+a['nombre']+' · '+a['bloques'][t['bloque']]+'</a>',1)
 text=text.replace('<footer',trail(t)+'\n<footer',1)
 (ROOT/dest).write_text(text)
print('44 recursos trasladados y enlazados por tema.')
