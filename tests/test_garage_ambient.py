"""Street vehicles live in ScriptVehicleTracking, outside the garage inventory."""
import json
import pathlib
import sys
import unittest
import zlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import synth
import garage as g
import vehicleshare
from test_garage_plates import record, section
from test_garage_upgrades import _make_garage_save


def fixture(duplicate=False, words=(g.ADVANCED_TRACKER,)):
    sections = synth.sections(_make_garage_save([]))
    raw = record(street=True, spec='cheetah2', words=words, plate=b'ABC  123')
    sections[g.SEC_VEH] = section([(123, zlib.crc32(raw), raw)])
    entry = {g.K_AMBIENT_KEY: 123, g.K_TRACK_SERIAL: -5, g.K_AMBIENT_OWNER: g._s32(g.OWNER_LUCIA),
             g.K_AMBIENT_ACTIVE: True}
    wrap = {g.K_TRACK_IMPOUND: [entry] * (2 if duplicate else 1),
            g.K_TRACK_WORLD: [{g.K_TRACK_SERIAL: -5, '$0x0c928991': {'$x': 12}}]}
    sections[g.SEC_TRACK] = json.dumps({g.SCRIPT: {g.fl.key(g.SEC_TRACK): {g.K_TRACK_WRAP: wrap}}}).encode()
    return synth.container(list(sections.items()))


class Ambient(unittest.TestCase):
    edit = {'experimental': True, 'ambientTrackers': {'0000007b': 'fffffffb'}}

    def test_tracker_only(self):
        b = fixture()
        before = g.read(b)
        self.assertFalse(before['vehicles'])
        car, = before['ambientVehicles']
        self.assertEqual((car['owner'], car['plate'], car['positionSaved']), ('lucia', 'ABC  123', True))
        out, _ = g.apply(b, self.edit)
        self.assertEqual(g.read(out)['ambientVehicles'][0]['trackerKind'], 'integrated')
        self.assertEqual(g.apply(out, self.edit)[0], out)
        for sec in (g.SEC_INV, g.SEC_TRACK):
            self.assertEqual(synth.sections(b)[sec], synth.sections(out)[sec])
        rec, = g.fl.payload(g.fl.Save(out).text(g.SEC_VEH), g.SEC_VEH)[g.K_RECORDS]
        self.assertEqual(g._record_raw(rec), record(street=True, spec='cheetah2', words=(g.INTEGRATED_TRACKER,),
                                                    plate=b'ABC  123'))

    def test_refuse_ambiguous_stale_and_unconfirmed(self):
        for b, edit in [(fixture(True), self.edit), (fixture(), dict(self.edit, experimental=False)),
                        (fixture(), dict(self.edit, ambientTrackers={'0000007b': '00000001'})),
                        (fixture(words=(g.ADVANCED_TRACKER,) * 2), self.edit)]:
            with self.assertRaises(g.fl.FeatureError):
                g.apply(b, edit)

    def test_copy_keeps_parts_and_plate_without_tracker(self):
        car, = g.read(fixture(words=(g.ADVANCED_TRACKER, g.record_words(record())[0])))['ambientVehicles']
        copied = vehicleshare.decode(car['copyCode'])
        self.assertEqual(copied['plate'], 'ABC  123')
        self.assertEqual(copied['words'], ['11111111'])
