#!/usr/bin/env python3
# L2 (Java): SetTextI18n -> getString(R.string.*) with format args
# TEMPLATE. The replacement engine is reusable; the entry table below is a
# small set of INVENTED generic examples — replace it with your own setText
# sites (same columns: file, old snippet, new snippet, resource name,
# resource value or None if the resource already exists).
# Each entry asserts the old snippet occurs exactly once in its file, then
# replaces it. Resource values use %1$s/%1$d placeholders; verify each
# placeholder's type against its argument at every site (%d for ints/longs,
# %s for strings) — never guess.
# Receiver rule: plain getString in an activity or fragment,
# Outer.this.getString inside an anonymous inner class, context.getString
# in a helper.
# Set R2_APP to your app checkout and JAVA_PKG to your Java package path
# (edit once below). No project path is hardcoded.
# Usage: R2_APP=/path/to/your-app python3 r2-l2-java.py  (log: /tmp/r2-l2-java.log)
import re, sys, os

APP = os.environ.get('R2_APP')
if not APP:
    raise SystemExit('Set R2_APP to your app checkout, e.g. export R2_APP=$HOME/your-app')
JAVA_PKG = '<your-package-path>'  # e.g. com/example/app -- edit once for your app
JAVA = APP + '/app/src/main/java/' + JAVA_PKG + '/'
STRINGS = APP + '/app/src/main/res/values/strings.xml'

log = open('/tmp/r2-l2-java.log', 'w', encoding='utf-8')
def say(s):
    print(s); log.write(s + '\n'); log.flush()

fails = []
# (file, old snippet, new snippet, resource name, resource value or None if reused)
E = []
def e(f, o, n, rn, rv):
    E.append((f, o, n, rn, rv))

# --- Invented examples (replace with your own sites) ---
# Example 1: plain string concatenation in an activity
e('ExampleActivity.java',
  '((TextView) findViewById(R.id.tv_welcome)).setText("Welcome, " + userName);',
  '((TextView) findViewById(R.id.tv_welcome)).setText(getString(R.string.example_welcome_format, userName));',
  'example_welcome_format', 'Welcome, %1$s')
# Example 2: an int count (note %1$d, not %1$s)
e('ExampleActivity.java',
  '((TextView) findViewById(R.id.tv_count)).setText("Done " + doneCount + " of " + totalCount);',
  '((TextView) findViewById(R.id.tv_count)).setText(getString(R.string.example_count_format, doneCount, totalCount));',
  'example_count_format', 'Done %1$d of %2$d')
# Example 3: same resource reused by a second site (value None)
e('ExampleActivity.java',
  'subtitle.setText("Done " + doneCount + " of " + totalCount);',
  'subtitle.setText(getString(R.string.example_count_format, doneCount, totalCount));',
  'example_count_format', None)
# Example 4: inside an anonymous inner class -- Outer.this receiver
e('ExampleActivity.java',
  'ExampleActivity.this.btnSend.setText((millis / 1000) + "s");',
  'ExampleActivity.this.btnSend.setText(ExampleActivity.this.getString(R.string.example_countdown_format, millis / 1000));',
  'example_countdown_format', '%1$ds')
# Example 5: a whole-sentence literal becomes a plain resource (no args)
e('ExampleActivity.java',
  'summary.setText("You have everything you need to keep going from here.");',
  'summary.setText(getString(R.string.example_summary));',
  'example_summary', 'You have everything you need to keep going from here.')
# Example 6: a helper using context.getString
e('ExampleHelper.java',
  'textView.setText(item.name + "  " + item.phone);',
  'textView.setText(context.getString(R.string.example_contact_format, item.name, item.phone));',
  'example_contact_format', '%1$s  %2$s')

say(f'table entries: {len(E)}')

def encode_value(v):
    v = v.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    v = v.replace("'", "\\'").replace('"', '\\"')
    if v != v.strip():
        v = '"' + v + '"'
    return v

# check name collisions with existing strings.xml
import xml.etree.ElementTree as ET
tree = ET.parse(STRINGS)
existing = {s.get('name') for s in tree.getroot().findall('string')}
new_resources = []
seen_res = set()
for f, old, new, rn, rv in E:
    if rn in existing:
        fails.append(f'resource name collision: {rn}')
        continue
    if rv is not None and rn not in seen_res:
        seen_res.add(rn)
        new_resources.append((rn, rv))

cache = {}
applied = 0
for f, old, new, rn, rv in E:
    if f not in cache:
        cache[f] = open(JAVA + f, encoding='utf-8').read()
    src = cache[f]
    c = src.count(old)
    if c != 1:
        fails.append(f'{f}: old snippet count={c} (want 1): {old[:90]}')
        continue
    cache[f] = src.replace(old, new, 1)
    applied += 1

for f, src in cache.items():
    open(JAVA + f, 'w', encoding='utf-8').write(src)

if new_resources:
    text = open(STRINGS, encoding='utf-8').read()
    assert text.rstrip().endswith('</resources>')
    block = ['\n    <!-- L2: Java setText extraction (%1$s / %1$d placeholders) -->']
    for rn, rv in new_resources:
        block.append(f'    <string name="{rn}">{encode_value(rv)}</string>')
    block.append('</resources>')
    text = text.rstrip()
    text = text[:text.rfind('</resources>')].rstrip() + '\n' + '\n'.join(block) + '\n'
    open(STRINGS, 'w', encoding='utf-8').write(text)

say(f'applied {applied}/{len(E)} replacements; new resources {len(new_resources)}')
say(f'FAILURES: {len(fails)}')
for x in fails:
    say('FAIL: ' + x)
log.close()
sys.exit(1 if fails else 0)
