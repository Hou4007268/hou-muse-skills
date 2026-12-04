#!/usr/bin/env python3
# L2 (layouts): HardcodedText -> strings.xml
# Template from one app's lint round (~350 sites there).
# Set R2_APP to your app checkout (no project path is hardcoded).
# Usage: R2_APP=/path/to/your-app python3 r2-l2-layout.py  (log: /tmp/r2-l2-layout.log)
# - Per baseline site (file+line), replace android:text/hint/contentDescription/title
#   literal with @string/<name>; value decoded from XML entities for dedupe.
# - Dedupe map seeded from existing strings.xml (e.g. "返回" reuses common_back).
# - New names: <layout>_<attr>_<nn> from first occurrence (mechanical names; 351 items).
# - strings.xml values: & < > escaped, ' -> \', " -> \", real newline -> \n,
#   leading/trailing spaces preserved by wrapping in double quotes.
#   Backslash sequences (\n, \uXXXX) are left untouched (aapt interprets them).
import re, sys, os, html, xml.etree.ElementTree as ET

APP = os.environ.get('R2_APP')
if not APP:
    raise SystemExit('Set R2_APP to your app checkout, e.g. export R2_APP=$HOME/your-app')
BASELINE = APP + '/app/lint-baseline.xml'
RES = APP + '/app/src/main/res'
STRINGS = RES + '/values/strings.xml'

log = open('/tmp/r2-l2-layout.log', 'w', encoding='utf-8')
def say(s):
    print(s); log.write(s + '\n'); log.flush()

fails = []
ATTR_RE = re.compile(r'android:(text|hint|contentDescription|title)="([^"]*)"')
ATTR_SHORT = {'text': 'text', 'hint': 'hint', 'contentDescription': 'desc', 'title': 'title'}

def encode_value(v):
    # v is the decoded value (XML entities resolved, backslash escapes intact).
    v = v.replace('\r\n', '\n').replace('\r', '\n')
    v = v.replace('\n', '\\n').replace('\t', '\\t')
    v = v.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    v = v.replace("'", "\\'").replace('"', '\\"')
    if v != v.strip():
        v = '"' + v + '"'
    return v

def decode_strings_value(text):
    # strings.xml text as Android sees it: surrounding double quotes are not content.
    if text is None:
        return ''
    if len(text) >= 2 and text.startswith('"') and text.endswith('"'):
        text = text[1:-1]
    return text

# seed dedupe map from existing strings.xml
tree = ET.parse(STRINGS)
existing_names = set()
value_to_name = {}
for s in tree.getroot().findall('string'):
    name = s.get('name')
    existing_names.add(name)
    value_to_name[decode_strings_value(s.text or '')] = name
say(f'seeded {len(existing_names)} existing strings')

t = ET.parse(BASELINE)
root = t.getroot()
sites = []
seen = set()
for i in root.findall('issue'):
    if i.get('id') != 'HardcodedText':
        continue
    for l in i.findall('location'):
        f = re.sub(r'^.*/' + re.escape(os.path.basename(APP)) + r'/', '', l.get('file', ''))
        key = (f, int(l.get('line')))
        if key in seen:
            continue
        seen.add(key)
        sites.append(key)
say(f'HardcodedText baseline sites: {len(sites)}')

# group sites by file, in file order then line order
from collections import defaultdict
by_file = defaultdict(list)
for f, ln in sites:
    by_file[f].append(ln)
for f in by_file:
    by_file[f].sort()

new_resources = []  # (name, encoded_value, first_file)
per_file_new = defaultdict(int)
per_file_repl = defaultdict(int)
files_cache = {}
for f in sorted(by_file):
    path = APP + '/app/' + f
    lines = open(path, encoding='utf-8').read().split('\n')
    files_cache[f] = lines
    prefix = os.path.basename(f).rsplit('.', 1)[0]
    for ln in by_file[f]:
        line = lines[ln - 1]
        m = ATTR_RE.search(line)
        if not m:
            fails.append(f'{f}:{ln}: no android:text/hint/contentDescription/title attr on line: {line.strip()[:100]}')
            continue
        attr, raw = m.group(1), m.group(2)
        decoded = html.unescape(raw)
        name = value_to_name.get(decoded)
        if name is None:
            per_file_new[f] += 1
            name = f"{prefix}_{ATTR_SHORT[attr]}_{per_file_new[f]:02d}"
            if name in existing_names:
                fails.append(f'name collision: {name}')
                continue
            existing_names.add(name)
            value_to_name[decoded] = name
            new_resources.append((name, encode_value(decoded), f))
        old_sub = f'android:{attr}="{raw}"'
        if line.count(old_sub) != 1:
            fails.append(f'{f}:{ln}: attr substring count != 1: {old_sub[:80]}')
            continue
        lines[ln - 1] = line.replace(old_sub, f'android:{attr}="@string/{name}"', 1)
        per_file_repl[f] += 1

for f, lines in files_cache.items():
    open(APP + '/app/' + f, 'w', encoding='utf-8').write('\n'.join(lines))

# append new resources to strings.xml, grouped by first-occurrence file
if new_resources:
    text = open(STRINGS, encoding='utf-8').read()
    assert text.rstrip().endswith('</resources>')
    block = ['\n    <!-- L2: layout hardcoded-text extraction (mechanical names: <layout>_<attr>_<nn>, first occurrence, reused across layouts) -->']
    cur = None
    for name, val, f in new_resources:
        if f != cur:
            cur = f
            block.append(f'    <!-- {f} -->')
        block.append(f'    <string name="{name}">{val}</string>')
    block.append('</resources>')
    text = text.rstrip()
    text = text[:text.rfind('</resources>')].rstrip() + '\n' + '\n'.join(block) + '\n'
    open(STRINGS, 'w', encoding='utf-8').write(text)

total_repl = sum(per_file_repl.values())
say(f'replaced {total_repl} sites in {len(per_file_repl)} files; new resources {len(new_resources)}')
for f in sorted(per_file_repl):
    say(f'  {f}: replaced {per_file_repl[f]}, new {per_file_new[f]}')
say(f'FAILURES: {len(fails)}')
for x in fails:
    say('FAIL: ' + x)
log.close()
sys.exit(1 if fails else 0)
