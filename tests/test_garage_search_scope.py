import subprocess
import unittest
from pathlib import Path


class GarageUiTest(unittest.TestCase):
    def test_garage_search_scope(self):
        script = r"""
const assert = require('node:assert/strict');
const source = require('node:fs').readFileSync('ui/app.js', 'utf8');
const esc = String, T = String, ic = () => '';

const S = {ga: {garageKey:'selected', looseFilter:'story'}};
const buttons = ['', 'selected'].map(key => ({dataset:{key}, classList:{toggle(){}},
  setAttribute(name, value) { this[name] = value; }}));
const main = {querySelectorAll: () => buttons};
const el = {dataset:{gaMineQ:''}, value:'avarus'};
const clearTimeout = () => {}, setTimeout = () => {};
const handler = source.match(/    if \(el.dataset.gaMineQ !== undefined\) \{[\s\S]*?\n    \}/)[0];
eval(handler);

assert.equal(S.ga.mineQ, 'avarus');
assert.equal(S.ga.garageKey, '');
assert.equal(S.ga.looseFilter, '');
assert.equal(buttons[0]['aria-pressed'], 'true');
assert.equal(buttons[1]['aria-pressed'], 'false');
"""
        subprocess.run(["node", "-e", script], cwd=Path(__file__).resolve().parents[1], check=True)
