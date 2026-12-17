import subprocess
import unittest
from pathlib import Path


class GarageUiTest(unittest.TestCase):
    def test_garage_plate_preview(self):
        script = r"""
const assert = require('node:assert/strict');
const source = require('node:fs').readFileSync('ui/app.js', 'utf8');
const esc = String, T = String, ic = () => '';
const gaPlatePic = eval('(' + source.match(/  function gaPlatePic\([^]*?\n  \}/)[0] + ')');

const html = '<span class="ga-plate-pv">' + gaPlatePic('VBFIGHTR') + '</span>';

assert.doesNotMatch(html, /class="seal"/);
assert.equal(html.replace(/<[^>]+>/g, ''), 'VBFIGHTR');
assert.match(gaPlatePic('FST  LNE'), /class="seal"/);
"""
        subprocess.run(["node", "-e", script], cwd=Path(__file__).resolve().parents[1], check=True)
