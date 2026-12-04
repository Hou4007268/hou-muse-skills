#!/usr/bin/env python3
# L1: MissingSuperCall + WrongConstant fixes, asserted against the lint baseline.
# Template from one app's lint round (7 fragments, ~100 WrongConstant sites there).
# Set R2_APP to your app checkout and JAVA_PKG to your Java package path
# (edit the two lines below once). No project path is hardcoded.
# Usage: R2_APP=/path/to/your-app python3 r2-l1.py  (log: /tmp/r2-l1.log)
import re, sys, os, xml.etree.ElementTree as ET

APP = os.environ.get('R2_APP')
if not APP:
    raise SystemExit('Set R2_APP to your app checkout, e.g. export R2_APP=$HOME/your-app')
JAVA_PKG = '<your-package-path>'  # e.g. com/example/app -- edit once for your app
JAVA = APP + '/app/src/main/java/' + JAVA_PKG + '/'
BASELINE = APP + '/app/lint-baseline.xml'

log = open('/tmp/r2-l1.log', 'w', encoding='utf-8')
def say(s):
    print(s); log.write(s + '\n'); log.flush()

fails = []
fixed = {'MissingSuperCall': 0, 'WrongConstant': 0}

# ---------- MissingSuperCall x7 ----------
# Evidence (checked in the example round): all listed fragments extend plain androidx.fragment.app.Fragment;
# zero ViewModelProvider/viewModels/new ViewModel usage anywhere in the java tree;
# the override returns u0.a.f4680b, an empty CreationExtras singleton (u0.b.get() always null).
# No ViewModel is ever created, so the extras are never consulted. Deleting the override
# restores Fragment's default extras (Application + saved-state keys) -- strictly more
# correct if a ViewModel is added later, and behaviour-neutral today.
# List ONLY the fragments you verified by hand (plain Fragment subclass, no
# ViewModel usage anywhere, override returns an empty CreationExtras singleton).
# The example project listed 7 fragments here; replace with your own.
FRAGMENTS = ['<YourFragment1>', '<YourFragment2>']
for name in FRAGMENTS:
    p = JAVA + name + '.java'
    src = open(p, encoding='utf-8').read()
    pat_about = '    @Override // androidx.lifecycle.i\n    public u0.b getDefaultViewModelCreationExtras() {\n        return u0.a.f4680b;\n    }\n'
    pat = '    @Override\n    public u0.b getDefaultViewModelCreationExtras() {\n        return u0.a.f4680b;\n    }\n'
    if pat_about in src:
        # This fragment's override carries a trailing comment and is preceded by
        # a blank line after the class line; drop the method plus one following
        # blank line if present.
        src2 = src.replace(pat_about, '', 1)
        src2 = src2.replace(f'public class {name} extends Fragment {{\n\n', f'public class {name} extends Fragment {{\n', 1)
        if src2 == src:
            fails.append(f'MissingSuperCall {name}: replace no-op'); continue
        open(p, 'w', encoding='utf-8').write(src2)
        fixed['MissingSuperCall'] += 1
    elif pat in src:
        # Override is preceded by a blank line (asserted); remove block + one blank line,
        # leaving exactly one blank line separation.
        src2 = src.replace('\n\n' + pat, '\n', 1)
        if src2 == src:
            fails.append(f'MissingSuperCall {name}: replace no-op (blank-line context?)'); continue
        open(p, 'w', encoding='utf-8').write(src2)
        fixed['MissingSuperCall'] += 1
    else:
        fails.append(f'MissingSuperCall {name}: override pattern NOT FOUND')

# u0 stubs: only referenced by the 7 deleted overrides (full-tree grep verified).
import subprocess
ref = subprocess.run(['grep', '-rn', 'u0\\.a\\|u0\\.b', JAVA], capture_output=True, text=True).stdout.strip()
if ref:
    fails.append('u0 stubs still referenced:\n' + ref)
else:
    import os
    for f in ['u0/a.java', 'u0/b.java']:
        pp = APP + '/app/src/main/java/' + f
        if os.path.exists(pp):
            os.remove(pp)
            say(f'removed now-unreferenced stub {f}')
        else:
            fails.append(f'u0 stub missing: {f}')

# ---------- WrongConstant x106 ----------
# value-equivalent replacements (Android constant values verified):
# Toast 0=LENGTH_SHORT, 1=LENGTH_LONG; View 0=VISIBLE, 8=GONE;
# Intent 268435456=FLAG_ACTIVITY_NEW_TASK, 1=FLAG_GRANT_READ_URI_PERMISSION;
# MediaRecorder AudioSource 1=MIC, OutputFormat 2=MPEG_4, AudioEncoder 3=AAC;
# MeasureSpec 0=UNSPECIFIED; TypedValue 1=COMPLEX_UNIT_DIP;
# LinearLayout 1=VERTICAL; Typeface 1=BOLD.
t = ET.parse(BASELINE)
root = t.getroot()
entries = []
for i in root.findall('issue'):
    if i.get('id') != 'WrongConstant':
        continue
    for l in i.findall('location'):
        f = re.sub(r'^.*/' + re.escape(os.path.basename(APP)) + r'/', '', l.get('file', ''))
        entries.append((f, int(l.get('line')), i.get('message') or ''))
say(f'WrongConstant baseline entries: {len(entries)}')

# group replacements per file+line so multi-occurrence lines are done once
def repl_for_line(line, msg):
    n = 0
    if msg.startswith('Must be one of: Toast.LENGTH_SHORT'):
        for old, new in [(', 0)', ', Toast.LENGTH_SHORT)'), (', 1)', ', Toast.LENGTH_LONG)')]:
            c = line.count(old)
            if c:
                line = line.replace(old, new); n += c
    elif msg.startswith('Must be one of: View.VISIBLE'):
        for old, new in [('setVisibility(0)', 'setVisibility(View.VISIBLE)'), ('setVisibility(8)', 'setVisibility(View.GONE)'), ('? 0 : 8', '? View.VISIBLE : View.GONE'), ('? 8 : 0', '? View.GONE : View.VISIBLE')]:
            c = line.count(old)
            if c:
                line = line.replace(old, new); n += c
    elif msg.startswith('Must be one or more of: Intent.FLAG_GRANT_READ'):
        for old, new in [('addFlags(268435456)', 'addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)'), ('addFlags(1)', 'addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)')]:
            c = line.count(old)
            if c:
                line = line.replace(old, new); n += c
    elif 'AudioSource' in msg:
        if 'setAudioSource(1)' in line:
            line = line.replace('setAudioSource(1)', 'setAudioSource(MediaRecorder.AudioSource.MIC)'); n += 1
    elif 'OutputFormat' in msg:
        if 'setOutputFormat(2)' in line:
            line = line.replace('setOutputFormat(2)', 'setOutputFormat(MediaRecorder.OutputFormat.MPEG_4)'); n += 1
    elif 'AudioEncoder' in msg:
        if 'setAudioEncoder(3)' in line:
            line = line.replace('setAudioEncoder(3)', 'setAudioEncoder(MediaRecorder.AudioEncoder.AAC)'); n += 1
    elif 'MeasureSpec' in msg:
        if 'makeMeasureSpec(0, 0)' in line:
            line = line.replace('makeMeasureSpec(0, 0)', 'makeMeasureSpec(0, View.MeasureSpec.UNSPECIFIED)'); n += 1
    elif 'TypedValue.COMPLEX_UNIT' in msg:
        if 'applyDimension(1,' in line:
            line = line.replace('applyDimension(1,', 'applyDimension(TypedValue.COMPLEX_UNIT_DIP,'); n += 1
    elif 'LinearLayout.HORIZONTAL' in msg:
        if 'setOrientation(1)' in line:
            line = line.replace('setOrientation(1)', 'setOrientation(LinearLayout.VERTICAL)'); n += 1
    elif 'Typeface.NORMAL' in msg:
        if 'setTypeface(null, 1)' in line:
            line = line.replace('setTypeface(null, 1)', 'setTypeface(null, Typeface.BOLD)'); n += 1
    else:
        return line, -1
    return line, n

# load each touched file once
files = {}
for f, ln, msg in entries:
    if f not in files:
        files[f] = open(APP + '/app/' + f, encoding='utf-8').read().split('\n')
done_lines = set()
for f, ln, msg in entries:
    if (f, ln) in done_lines:
        continue  # same line listed twice (e.g. two setVisibility calls on one line)
    done_lines.add((f, ln))
    lines = files[f]
    old = lines[ln - 1]
    new, n = repl_for_line(old, msg)
    if n == -1:
        fails.append(f'WrongConstant {f}:{ln}: unhandled message: {msg[:80]}')
    elif n == 0:
        fails.append(f'WrongConstant {f}:{ln}: pattern not found on line: {old.strip()[:100]}')
    else:
        lines[ln - 1] = new
        fixed['WrongConstant'] += n

for f, lines in files.items():
    open(APP + '/app/' + f, 'w', encoding='utf-8').write('\n'.join(lines))

# ---------- imports ----------
# Add missing imports for the constants now used.
NEED = [
    ('android.view.View', lambda s: 'View.VISIBLE' in s or 'View.GONE' in s or 'View.MeasureSpec' in s),
    ('android.content.Intent', lambda s: 'Intent.FLAG_' in s),
    ('android.media.MediaRecorder', lambda s: 'MediaRecorder.' in s),
    ('android.util.TypedValue', lambda s: 'TypedValue.COMPLEX_UNIT_DIP' in s),
    ('android.widget.LinearLayout', lambda s: 'LinearLayout.VERTICAL' in s),
    ('android.graphics.Typeface', lambda s: 'Typeface.BOLD' in s),
]
import glob
for path in glob.glob(JAVA + '*.java'):
    src = open(path, encoding='utf-8').read()
    changed = False
    for imp, need in NEED:
        if need(src) and f'import {imp};' not in src:
            # insert after the last import line
            imps = [m.start() for m in re.finditer(r'^import .*;$', src, re.M)]
            if not imps:
                fails.append(f'import insert: no import block in {path}')
                continue
            last = src.rfind('\n', 0, imps[-1])
            nxt = src.find('\n', imps[-1])
            src = src[:nxt + 1] + f'import {imp};\n' + src[nxt + 1:]
            changed = True
            say(f'added import {imp} to {path.split("/")[-1]}')
    if changed:
        open(path, 'w', encoding='utf-8').write(src)

say(f"FIXED MissingSuperCall={fixed['MissingSuperCall']} WrongConstant_replacements={fixed['WrongConstant']}")
say(f'FAILURES: {len(fails)}')
for x in fails:
    say('FAIL: ' + x)
log.close()
sys.exit(1 if fails else 0)
