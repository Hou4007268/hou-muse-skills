#!/usr/bin/env python3
# Verify catalog datafication equivalence: old switch-case literals (pristine copy)
# vs new SERVICE_CATALOG table + strings.xml resources (modified copy).
# Template: set JAVA_PKG to your Java package path (edit once below) and
# replace the example service name with the one entry in your catalog that
# already uses string resources (if any; delete that block if none does).
# Usage: python3 r2-catalog-check.py <pristine_root> <modified_root>
import re, sys, html, xml.etree.ElementTree as ET

OLD, NEW = sys.argv[1], sys.argv[2]
JAVA_PKG = '<your-package-path>'  # e.g. com/example/app -- edit once for your app
STR = r'"((?:[^"\\]|\\.)*)"'

def java_unescape(s):
    # Java source literal content -> actual string value
    out, i = '', 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s):
            n = s[i + 1]
            out += {'n': '\n', 't': '\t', 'r': '\r', '"': '"', "'": "'", '\\': '\\'}.get(n, n)
            i += 2
        else:
            out += c; i += 1
    return out

def xml_unescape_res(text):
    # strings.xml resource text -> actual string value (Android rules, approx):
    # surrounding quotes stripped; \n \t \' \" \\ unescaped; entities resolved by parser.
    if text is None:
        return ''
    if len(text) >= 2 and text.startswith('"') and text.endswith('"'):
        text = text[1:-1]
    return java_unescape(text)

old_src = open(f'{OLD}/app/src/main/java/{JAVA_PKG}/ServiceDetailActivity.java', encoding='utf-8').read()
new_src = open(f'{NEW}/app/src/main/java/{JAVA_PKG}/ServiceDetailActivity.java', encoding='utf-8').read()
tree = ET.parse(f'{NEW}/app/src/main/res/values/strings.xml')
res = {}
for s in tree.getroot().findall('string'):
    res[s.get('name')] = xml_unescape_res(s.text or '')

case_re = re.compile(
    r'case ' + STR + r':\s*return new ServiceInfo\(' + STR + r', (R\.drawable\.\w+), ' + STR + r', ' + STR + r', ' + STR + r', ' + STR + r', (null|' + STR + r'), (null|' + STR + r')\);')
old = {}
for m in case_re.finditer(old_src):
    name, _n2, icon, price, desc, proc, notice, pid, _p, pnum, _q = m.groups()
    old[name] = {'icon': icon, 'price': java_unescape(price), 'desc': java_unescape(desc),
                 'proc': java_unescape(proc), 'notice': java_unescape(notice),
                 'pid': None if pid == 'null' else pid.strip('"'),
                 'pnum': None if pnum == 'null' else pnum.strip('"')}
# quick (old uses resources already)
qm = re.search(r'case "Example Service B":\s*return new ServiceInfo\("Example Service B", (R\.drawable\.\w+), ' + STR + r', getString\(R\.string\.(\w+)\), getString\(R\.string\.(\w+)\), getString\(R\.string\.(\w+)\), null, null\);', old_src)
old['Example Service B'] = {'icon': qm.group(1), 'price': java_unescape(qm.group(2)),
                   'desc': res[qm.group(3)], 'proc': res[qm.group(4)], 'notice': res[qm.group(5)],
                   'pid': None, 'pnum': None}
dm = re.search(r'default:\s*return new ServiceInfo\(str, (R\.drawable\.\w+), ' + STR + r', ' + STR + r', ' + STR + r', ' + STR + r', null, null\);', old_src)
old_default = {'icon': dm.group(1), 'price': java_unescape(dm.group(2)), 'desc': java_unescape(dm.group(3)),
               'proc': java_unescape(dm.group(4)), 'notice': java_unescape(dm.group(5))}

# new table
put_re = re.compile(r'SERVICE_CATALOG\.put\("([^"]+)", new CatalogEntry\((R\.drawable\.\w+), R\.string\.(\w+), R\.string\.(\w+), R\.string\.(\w+), R\.string\.(\w+), (null|"[^"]*"), (null|"[^"]*")\)\);')
new = {}
for m in put_re.finditer(new_src):
    name, icon, pr, dr, prc, nt, pid, pnum = m.groups()
    new[name] = {'icon': icon, 'price': res[pr], 'desc': res[dr], 'proc': res[prc], 'notice': res[nt],
                 'pid': None if pid == 'null' else pid.strip('"'),
                 'pnum': None if pnum == 'null' else pnum.strip('"')}
new_default = {'icon': None, 'price': res['service_catalog_default_price'], 'desc': res['service_catalog_default_desc'],
               'proc': res['service_catalog_default_process'], 'notice': res['service_catalog_default_notice']}

fails = 0
if 'getServiceInfo' in new_src and 'switch (str)' in new_src:
    print('FAIL: switch still present'); fails += 1
if sorted(old) != sorted(new):
    print('FAIL: key sets differ:', sorted(set(old) ^ set(new))); fails += 1
for name in sorted(old):
    if name not in new:
        continue
    for k in ['icon', 'price', 'desc', 'proc', 'notice', 'pid', 'pnum']:
        if old[name][k] != new[name][k]:
            print(f'FAIL {name} field {k}: old={old[name][k]!r} new={new[name][k]!r}'); fails += 1
for k in ['price', 'desc', 'proc', 'notice']:
    if old_default[k] != new_default[k]:
        print(f'FAIL default field {k}: old={old_default[k]!r} new={new_default[k]!r}'); fails += 1
print(f'checked {len(old)} services + default; failures: {fails}')
sys.exit(1 if fails else 0)
