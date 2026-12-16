# -*- coding: utf-8 -*-
"""Erzeugt todo/bNNNN.tsv (ID<TAB>englischer Text) aus der eigenen Extraktion.

Aufruf: python make_todo.py <ids.tsv> <extract_root/ff715342fa4b2d8f> <ausgabe_todo>
Die englischen Texte werden nicht mitgeliefert, sondern aus den eigenen Spieldateien gelesen.
"""
import os, sys
ids, ext, out = sys.argv[1:4]
sub = os.path.join(ext, '0', 'subtitles')
text = {}
for fn in os.listdir(sub):
    with open(os.path.join(sub, fn), encoding='utf-8', newline='') as f:
        for line in f.read().replace('\r', '').split('\n'):
            if '|' in line:
                k, t = line.split('|', 1)
                text[(fn, k)] = t
rows = []
for line in open(ids, encoding='utf-8').read().split('\n'):
    if line and not line.startswith('#'):
        i, fn, k = line.split('\t')
        rows.append((int(i), text[(fn, k)]))
os.makedirs(out, exist_ok=True)
for n in range(0, len(rows), 120):
    with open(os.path.join(out, 'b%04d.tsv' % (n // 120 + 1)), 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join('%d\t%s\n' % r for r in rows[n:n + 120]))
print('Zeilen:', len(rows))
