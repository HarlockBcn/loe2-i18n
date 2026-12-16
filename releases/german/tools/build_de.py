# -*- coding: utf-8 -*-
"""Baut die deutschen Untertitel in die englische Extraktion ein.

Aufruf: python build_de.py <toolkit_root> <extract_root>
  extract_root enthaelt die Ordner ff715342fa4b2d8f (Englisch) und a960d5177e5af6b9 (Deutsch, alt)
Ergebnis: <extract_root>\\work\\ff715342fa4b2d8f  (zum Repacken)
"""
import os, shutil, sys

root = sys.argv[1]
ext = sys.argv[2]
tdir = os.path.join(root, 'translations')
todo_dir = os.path.join(root, 'todo')
en_id, de_id = 'ff715342fa4b2d8f', 'a960d5177e5af6b9'
work_root = os.path.join(ext, 'work')
work = os.path.join(work_root, en_id)
if os.path.exists(work_root):
    shutil.rmtree(work_root)
shutil.copytree(os.path.join(ext, en_id), work)
en_sub = os.path.join(work, '0', 'subtitles')
de_sub = os.path.join(ext, de_id, '0', 'subtitles')

# --- eigene Uebersetzungen (id -> deutsch), id -> englisch ueber todo ---
id2en = {}
for fn in sorted(os.listdir(todo_dir)):
    with open(os.path.join(todo_dir, fn), encoding='utf-8') as f:
        for line in f.read().split('\n'):
            if '\t' in line:
                i, t = line.split('\t', 1)
                id2en[i] = t
mine = {}
for fn in sorted(os.listdir(tdir)):
    if fn.endswith('.tsv') and fn != 'overrides.tsv':
        with open(os.path.join(tdir, fn), encoding='utf-8') as f:
            for line in f.read().split('\n'):
                if '\t' in line:
                    i, t = line.split('\t', 1)
                    if i in id2en and t.strip():
                        mine[id2en[i]] = t
ov = os.path.join(tdir, 'overrides.tsv')
if os.path.exists(ov):
    with open(ov, encoding='utf-8') as f:
        for line in f.read().split('\n'):
            if '\t' in line and not line.startswith('#'):
                en, de = line.split('\t', 1)
                mine[en] = de
print('Eigene Uebersetzungen:', len(mine))


def parse(path):
    d = {}
    with open(path, encoding='utf-8') as f:
        for line in f.read().split('\n'):
            if '|' in line:
                k, t = line.split('|', 1)
                d[k] = t
    return d


def sid(k):
    return k.rsplit('-', 1)[-1]


de_global = {}
for fn in (os.listdir(de_sub) if os.path.isdir(de_sub) else []):
    for k, t in parse(os.path.join(de_sub, fn)).items():
        if t.strip():
            de_global.setdefault(sid(k), t)

# Die Spielschrift kann keine Umlaute -> Umschrift
UMAP = {'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss', 'Ä': 'Ae', 'Ö': 'Oe', 'Ü': 'Ue'}
UP = {'Ä': 'AE', 'Ö': 'OE', 'Ü': 'UE'}
PUNCT = {'ç': 'c', 'é': 'e', '„': '"', '“': '"', '”': '"', '‚': "'", '‘': "'", '’': "'",
         '–': '-', '—': '-', '…': '...', '«': '"', '»': '"', ' ': ' '}


def translit(t):
    out = []
    for i, c in enumerate(t):
        if c in UP or c == 'ß':
            prev = t[i - 1] if i > 0 else ' '
            nxt = t[i + 1] if i + 1 < len(t) else ' '
            upper_ctx = prev.isupper() or nxt.isupper()
            if c == 'ß':
                out.append('SS' if upper_ctx else 'ss')
            else:
                out.append(UP[c] if upper_ctx else UMAP[c])
        elif c in UMAP:
            out.append(UMAP[c])
        elif c in PUNCT:
            out.append(PUNCT[c])
        else:
            out.append(c)
    return ''.join(out)


stats = {'neu': 0, 'alt_de': 0, 'englisch': 0}
for fn in sorted(os.listdir(en_sub)):
    p = os.path.join(en_sub, fn)
    with open(p, encoding='utf-8', newline='') as f:
        raw = f.read()
    nl = '\r\n' if '\r\n' in raw else '\n'
    de_local = parse(os.path.join(de_sub, fn)) if os.path.exists(os.path.join(de_sub, fn)) else {}
    out = []
    for line in raw.split(nl):
        if '|' in line:
            k, t = line.split('|', 1)
            if t in mine and mine[t].strip():
                nt = translit(mine[t]); stats['neu'] += 1
            else:
                dt = de_local.get(k, '')
                if not dt.strip():
                    dt = de_global.get(sid(k), '')
                if dt.strip():
                    nt = translit(dt); stats['alt_de'] += 1
                else:
                    nt = t; stats['englisch'] += 1
            line = k + '|' + nt
        out.append(line)
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(nl.join(out))
print('Zeilen:', stats)
