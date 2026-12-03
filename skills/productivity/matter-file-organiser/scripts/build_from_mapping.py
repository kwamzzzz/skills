#!/usr/bin/env python3
"""Build a clean new folder from an approved file mapping.

Usage:
    python3 build_from_mapping.py --src "/original folder" \
        --dest "/New Clean Folder" --map map.json

map.json is either:
  { "mappings": [ {"src": "<relpath in --src>", "dest": "<relpath in --dest, incl. filename>"}, ... ] }
or just a bare list of those {src, dest} objects.

Behaviour (designed to be safe and non-destructive):
  * COPIES files from --src into --dest (the original is never touched).
  * Creates destination subfolders as needed.
  * On a name collision in the destination, suffixes " (duplicate copy)".
  * Skips junk (~$ lock files, .DS_Store).
  * Refuses to write Teams-illegal characters in any destination path.
  * Self-verifies: reports copied count, any source file NOT covered by the map,
    any missing source, collisions handled, and a final illegal-name scan.

--move   move instead of copy (rarely wanted; copy is the default and safer).
--force  overwrite an existing --dest folder.
"""
import os, sys, json, shutil, argparse

JUNK_PREFIX = ('~$',)
JUNK_EXACT = {'.DS_Store'}
ILLEGAL = set(':*?<>|\\')   # '/' is the path separator; checked per-component below

def illegal_component(name):
    if any(c in name for c in ILLEGAL):
        return True
    if name != name.strip():           # leading/trailing space
        return True
    if name.strip('.') == '':          # only dots
        return True
    return False

def illegal_path(relpath):
    return [c for c in relpath.split('/') if c and illegal_component(c)]

def load_map(path):
    data = json.load(open(path))
    if isinstance(data, dict):
        data = data.get('mappings', [])
    return data

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--dest', required=True)
    ap.add_argument('--map', required=True)
    ap.add_argument('--move', action='store_true')
    ap.add_argument('--force', action='store_true')
    args = ap.parse_args()

    src = os.path.abspath(args.src)
    dest = os.path.abspath(args.dest)
    if not os.path.isdir(src):
        sys.exit(f'--src not a folder: {src}')
    if os.path.exists(dest):
        if args.force:
            shutil.rmtree(dest)
        else:
            sys.exit(f'--dest already exists (use --force to replace): {dest}')
    os.makedirs(dest)

    mappings = load_map(args.map)

    # all real source files (for coverage check)
    src_files = set()
    for r, _, fs in os.walk(src):
        for f in fs:
            if f in JUNK_EXACT or f.startswith(JUNK_PREFIX):
                continue
            src_files.add(os.path.relpath(os.path.join(r, f), src))

    copied, missing, collisions, illegal, covered = 0, [], [], [], set()
    for m in mappings:
        s_rel, d_rel = m['src'], m['dest']
        s = os.path.join(src, s_rel)
        if not os.path.exists(s):
            missing.append(s_rel)
            continue
        bad = illegal_path(d_rel)
        if bad:
            illegal.append((d_rel, bad))
            continue
        covered.add(s_rel)
        d = os.path.join(dest, d_rel)
        os.makedirs(os.path.dirname(d), exist_ok=True)
        if os.path.exists(d):
            stem, ext = os.path.splitext(os.path.basename(d))
            d = os.path.join(os.path.dirname(d), stem + ' (duplicate copy)' + ext)
            collisions.append(os.path.relpath(d, dest))
        (shutil.move if args.move else shutil.copy2)(s, d)
        copied += 1

    uncovered = sorted(src_files - covered)

    print('=== BUILD REPORT ===')
    print('copied:', copied)
    print('missing sources (in map but not on disk):', missing or 'none')
    print('illegal destination paths (skipped):', illegal or 'none')
    print('collisions handled (suffixed):', collisions or 'none')
    print('UNCOVERED source files (on disk but absent from map):',
          uncovered or 'none  ✅ every file accounted for')

    # final scan of what we actually created
    leftover = []
    for r, dirs, _ in os.walk(dest):
        for dname in dirs:
            if illegal_component(dname):
                leftover.append(dname)
    print('illegal folder names in new tree:', leftover or 'none')
    total = sum(len([f for f in fs if f not in JUNK_EXACT]) for _, _, fs in os.walk(dest))
    print('total files in new folder:', total)

if __name__ == '__main__':
    main()
