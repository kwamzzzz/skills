#!/usr/bin/env python3
"""Recursively inventory a folder, with rich metadata for Word documents.

Usage:
    python3 inventory.py "/path/to/folder" [--json OUT.json] [--text-dir DIR]

For every file it records path, size and modified time. For .docx/.dotx files it
also reads the internal created/modified dates, revision count, last author,
title, whether tracked changes are present, an MD5 of the document body (to spot
true duplicates regardless of filename), and the first ~300 chars of cover text.

--text-dir additionally writes each Word document's full extracted text to
DIR/<label>.txt (handy for reconstructing a version lineage with subagents).

Plain stdlib only; no external dependencies.
"""
import os, sys, json, re, zipfile, hashlib, argparse, datetime

SKIP = {'.DS_Store'}

def is_word(p):
    return p.lower().endswith(('.docx', '.dotx'))

def _text(docxml: str) -> str:
    t = re.sub(r'</w:p>', '\n', docxml)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\n\s*\n+', '\n', t)
    return t.strip()

def word_meta(path):
    out = dict(created='', modified='', revision='', last_author='', title='',
               tracked='', body_md5='', cover='', full_text='')
    try:
        z = zipfile.ZipFile(path)
    except Exception as e:
        out['cover'] = f'[unreadable: {e}]'
        return out
    names = z.namelist()
    if 'docProps/core.xml' in names:
        core = z.read('docProps/core.xml').decode('utf8', 'ignore')
        def g(tag):
            m = re.search(r'<%s[^>]*>([^<]*)</%s>' % (tag, tag), core)
            return m.group(1) if m else ''
        out['created'] = g('dcterms:created')[:19]
        out['modified'] = g('dcterms:modified')[:19]
        out['revision'] = g('cp:revision')
        out['last_author'] = g('dc:creator') or g('cp:lastModifiedBy')
        out['title'] = g('dc:title')
    if 'word/document.xml' in names:
        doc = z.read('word/document.xml')
        out['tracked'] = 'yes' if (b'<w:ins ' in doc or b'<w:del ' in doc) else 'no'
        out['body_md5'] = hashlib.md5(doc).hexdigest()[:12]
        txt = _text(doc.decode('utf8', 'ignore'))
        out['full_text'] = txt
        out['cover'] = txt[:300]
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder')
    ap.add_argument('--json', default='')
    ap.add_argument('--text-dir', default='')
    args = ap.parse_args()

    root = os.path.abspath(args.folder)
    if not os.path.isdir(root):
        sys.exit(f'not a folder: {root}')
    if args.text_dir:
        os.makedirs(args.text_dir, exist_ok=True)

    files = []
    for r, _, fs in os.walk(root):
        for f in fs:
            if f in SKIP or f.startswith('~$'):
                continue
            files.append(os.path.join(r, f))
    files.sort()

    records = []
    for i, p in enumerate(files):
        rel = os.path.relpath(p, root)
        st = os.stat(p)
        rec = dict(label='f%03d' % i, rel=rel, name=os.path.basename(p),
                   ext=os.path.splitext(p)[1].lower(), size=st.st_size,
                   modified=datetime.datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d'))
        if is_word(p):
            wm = word_meta(p)
            if args.text_dir and wm.get('full_text'):
                with open(os.path.join(args.text_dir, rec['label'] + '.txt'), 'w') as fh:
                    fh.write('REL: %s\n\n%s' % (rel, wm['full_text']))
            wm.pop('full_text', None)
            rec.update(wm)
        records.append(rec)

    # duplicate groups by body hash
    by_hash = {}
    for r in records:
        h = r.get('body_md5')
        if h:
            by_hash.setdefault(h, []).append(r['rel'])
    dupes = {h: v for h, v in by_hash.items() if len(v) > 1}

    payload = dict(root=root, count=len(records), files=records, duplicate_groups=dupes)
    if args.json:
        with open(args.json, 'w') as fh:
            json.dump(payload, fh, indent=1, ensure_ascii=False)
        print('wrote %d records to %s' % (len(records), args.json))
    else:
        print(json.dumps(payload, indent=1, ensure_ascii=False))

    if dupes:
        print('\nBYTE-IDENTICAL DUPLICATE GROUPS:')
        for h, v in dupes.items():
            print('  *', ' | '.join(v))

if __name__ == '__main__':
    main()
