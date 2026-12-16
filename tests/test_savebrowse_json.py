"""The JSON view reads the whole current node without changing the saved tokens."""
import html
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synth
import savebrowse


class RawJson(unittest.TestCase):
    def test_section_and_subtree_ignore_browser_pagination(self):
        messages = json.dumps([{'body': 'x' * 300}] * 205 + [{'body': 'last message'}])
        section = '{"messages":' + messages + ',"other":false}'
        save = synth.container([(123, section.encode()), (456, b'{"otherSection":true}')])
        self.assertEqual(savebrowse.raw_json(save, 123, []), section)
        self.assertEqual(savebrowse.raw_json(save, 123, ['messages']), messages)
        self.assertEqual(savebrowse.raw_json(save, 123, ['messages', 205]), '{"body": "last message"}')

    def test_highlighting_preserves_numeric_spelling_duplicates_and_escaped_text(self):
        raw = r'{"id":18446744073709551615,"id":-1.230000e+05,"x":["a \"quote\" </code><img> &",true,false,null,{},[]]}'
        script = r"""
const src = require('fs').readFileSync('ui/app.js', 'utf8');
const esc = eval(src.match(/  const esc = (.*);\n/)[1]);
const render = eval('(' + src.match(/  function sdJsonHtml\([^]*?\n  \}/)[0] + ')');
process.stdout.write(render(require('fs').readFileSync(0, 'utf8')));
"""
        markup = subprocess.check_output(['node', '-e', script], text=True, input=raw,
                                         cwd=Path(__file__).resolve().parents[1])
        self.assertNotIn('<img>', markup)
        text = html.unescape(re.sub(r'</?span[^>]*>', '', markup))
        self.assertEqual(json.loads(text), json.loads(raw))
        self.assertIn('"id": 18446744073709551615,', text)
        self.assertIn('"id": -1.230000e+05,', text)
