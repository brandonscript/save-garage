import subprocess
import unittest
from pathlib import Path


class GarageUiTest(unittest.TestCase):
    def test_garage_card_actions(self):
        script = r"""
const assert = require('node:assert/strict');
const source = require('node:fs').readFileSync('ui/app.js', 'utf8');
const esc = String, T = String, ic = () => '';
const gaCarActions = eval('(' + source.match(/  function gaCarActions\([^]*?\n  \}/)[0] + ')');
const gaMoveAction = eval('(' + source.match(/  function gaMoveAction\([^]*?\n  \}/)[0] + ')');

const S = {ga: {open: {}}};
const gaDraft = () => ({remove: {}, replace: {}});
const vshAt = () => null, ga3CarCount = () => 0;
const gaMoveKey = v => v.key, gaMoveOf = () => '';
const GA_MOVE_WHY = {one_spot: 'This garage has only one spot.'};
const html = gaCarActions('sample', {key:'car', where:'garage', moveWhy:'one_spot'},
  {id:'spot'}, 'card');

assert.match(html, /data-act="ga-rmcar"/);
assert.match(html, /disabled aria-describedby="card-move-note"/);
assert.match(html, /id="card-move-note">This garage has only one spot/);
"""
        subprocess.run(["node", "-e", script], cwd=Path(__file__).resolve().parents[1], check=True)
