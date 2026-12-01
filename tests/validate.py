from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
p = json.loads((root/'.claude-plugin/plugin.json').read_text())
m = json.loads((root/'.claude-plugin/marketplace.json').read_text())
assert m['plugins'][0]['name'] == p['name']
assert m['plugins'][0]['version'] == p['version']
expected = {'context','design','expressions','widgets','hardware','firmware','simulator','documentation','ota','validator'}
assert {f.parent.name for f in root.glob('skills/*/SKILL.md')} == expected
for name in expected:
    s = (root/'skills'/name/'SKILL.md').read_text(encoding='utf-8')
    assert s.startswith('---\nname: '+name+'\n') and 'description:' in s
assert (root/'references/project.md').is_file()
print('PASS: manifests, 10 skills and reference structure')

