#!/usr/bin/env python3
"""Builds every edition of Builder's Blueprint from this folder. No tools needed except Python 3."""
import os,json,re,shutil
D=os.path.dirname(os.path.abspath(__file__));O=os.path.join(D,'build');rd=lambda n:open(os.path.join(D,n),encoding='utf8').read()
s=rd('app.js')
for k,f in(('TEX','tex.js'),('OPS','ops.js'),('WORLD','world.js'),('ELEV','elev.js'),('PLAN','plan.js'),('CARE','care.js'),('GUIDE','guide.js'),('RSET','rset.js')):assert s.count('/*%s*/'%k)==1;s=s.replace('/*%s*/'%k,rd(f))
V=re.search(r"APPV='([\d.]+)'",s)[1];assert json.loads(rd('history.json'))[0]['version']==V,'add this version to history.json';sh=rd('shell.html')
SEARCH='<meta name="claude:search" content="Builder\'s Blueprint: interactive 3D Minecraft Bedrock blueprint viewer, build planner and repair companion. Import .mcstructure files, view textured blocks, build layer by layer, preview how farms operate, plan coordinates, beacons and chunks, and track materials. View, Build, Materials and Library tabs. Similar to a schematic or litematica viewer.">'
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@600&family=Rubik:wght@400;500;600&display=swap">'
PWA='<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png"><meta name="theme-color" content="#1d4ea8"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Blueprint">'
# the farm map and test results go into private copies only, never into the public site files
PV=os.path.join(D,'private.json');PV=rd('private.json').strip() if os.path.exists(PV) else 'null'
def page(head,search,b,priv=False):
    o=sh.replace('<!--SEARCH-->\n',search+'\n' if search else '').replace('<!--HEAD-->\n',head+'\n' if head else '').replace('/*APP*/',s.replace('/*PRIVATE*/null',PV) if priv else s);return o.replace('<html lang="en">','<html lang="en" data-build="%s">'%b) if b else o
G=os.path.join(O,'github-pages');os.makedirs(G,exist_ok=True)
def w(p,x):open(p,'w',encoding='utf8').write(x)
off=page('','','offline');mine=page('','','offline',True);w(O+'/index.html',page(FONT,SEARCH,'',True));w(O+'/viewer-source.txt',mine);w(O+'/Builders-Blueprint.html',mine);w(G+'/index.html',page(PWA,'','pwa'));w(G+'/viewer-source.txt',off)
w(G+'/sw.js',rd('sw.js').replace('%VERSION%',V));w(G+'/version.json',json.dumps({'version':V,'channel':'stable','notes':json.loads(rd('notes.json')),'history':json.loads(rd('history.json'))},indent=1));w(G+'/.nojekyll','')
for f in os.listdir(D+'/static'):shutil.copy(D+'/static/'+f,G)
w('/tmp/x.js' if os.path.isdir('/tmp') else O+'/x.js',s);print(V,len(off))
