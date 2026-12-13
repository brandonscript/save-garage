import subprocess
import unittest
from pathlib import Path


class GarageUiTest(unittest.TestCase):
    def test_garage_search_scope(self):
        script = r"""
const assert = require('node:assert/strict');
const source = require('node:fs').readFileSync('ui/app.js', 'utf8');
const S = {ga: {garageKey: 'selected', looseFilter: 'story'}};
const button = pressed => ({pressed, setAttribute(name, value) {
  assert.equal(name, 'aria-pressed');
  this.pressed = value;
}});
const all = button('false'), selected = button('true');
const buttons = new Map([
  ['[data-act="ga-gfilter"][aria-pressed="true"]', selected],
  ['[data-act="ga-gfilter"][data-key=""]', all],
]);
const main = {querySelector: selector => buttons.get(selector)};
const el = {dataset: {gaMineQ: ''}, value: '  '};
const clearTimeout = () => {}, setTimeout = () => {};
const gaSearchAllGarages = eval('(' + source.match(/  function gaSearchAllGarages\([^]*?\n  \}/)[0] + ')');
const handler = source.match(/    if \(el.dataset.gaMineQ !== undefined\) \{[\s\S]*?\n    \}/)[0];

eval(handler);
assert.equal(S.ga.garageKey, 'selected');
assert.equal(S.ga.looseFilter, 'story');
el.value = 'avarus';
eval(handler);
assert.equal(S.ga.mineQ, 'avarus');
assert.equal(S.ga.garageKey, '');
assert.equal(S.ga.looseFilter, '');
assert.equal(all.pressed, 'true');
assert.equal(selected.pressed, 'false');
"""
        subprocess.run(["node", "-e", script], cwd=Path(__file__).resolve().parents[1], check=True)
