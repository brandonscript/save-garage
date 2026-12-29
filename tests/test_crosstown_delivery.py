import subprocess
import unittest
from pathlib import Path


class GarageUiTest(unittest.TestCase):
    def test_crosstown_delivery(self):
        script = r"""
const assert = require('node:assert/strict');
const source = require('node:fs').readFileSync('ui/app.js', 'utf8');
const esc = String, T = String, ic = () => '';
const gaRegistrationEstimate = eval('(' + source.match(/  function gaRegistrationEstimate\([^]*?\n  \}/)[0] + ')');
const gaProperties = eval('(' + source.match(/  function gaProperties\([^]*?\n  \}/)[0] + ')');

const id = 'a5e222d4';
const garage = {properties: [{id, kind: 'edition', owned: true, garages: []}],
  editionCars: [{garage: id, model: 'elegy', donor: true}]};
const S = {garage: {sample: garage}, ga: {}};
const gaIndex = () => ({editionOf: {[id]: 'GTA+'}});
const gaDraft = () => ({add: {}, give: {}});
const gaExpOn = () => true, gaVehicles = () => 0;
const GA_EXP = new Set(), GA_KIND = {edition: 'Edition garage'};
const gaPropTitle = () => 'Crosstown Garage', riskTag = () => '', gaUnownHTML = () => '', gaRecoverHTML = () => '', gaHouseHTML = () => '';
const nf = new Intl.NumberFormat('en');
const plan = {spots: new Map(), edBlocked: {}};
const render = () => gaProperties({file: 'sample'}, plan);
const html = render();

assert.match(html, /role="tooltip"[^>]*>[^<]*claim it in GTA/i);
garage.properties[0].owned = false;
assert.match(render(), /data-ga-elegy="elegy"/);
garage.editionCars[0].owned = true;
assert.doesNotMatch(render(), /data-ga-elegy|Repair missing Elegy/);
"""
        subprocess.run(["node", "-e", script], cwd=Path(__file__).resolve().parents[1], check=True)
