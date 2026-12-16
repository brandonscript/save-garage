"""Reload locations for the editor. No server, browser profile, or personal saves needed."""
import pathlib
import subprocess
import unittest


class EditorLocation(unittest.TestCase):
    def test_editor_routes(self):
        script = r"""
const assert = require('node:assert/strict');
const src = require('node:fs').readFileSync('ui/app.js', 'utf8');
const block = (start, end) => src.slice(src.indexOf(start), src.indexOf(end, src.indexOf(start)));
const SECTIONS = eval(block('  const SECTIONS = ', '];').split(' = ')[1] + ']');
const st = {draftSession:'one', job:{status:'idle'}, slots:[{file:'sdimg_a'}, {file:'sdimg_b'}, {file:'sdimg_c',decrypt:'waiting'}]};
let view = 'edit', returnFile = null;
const viewFor = () => view, xboxUI = () => false, pendingDec = s => !!s.decrypt;
const location = {hash:''}, history = {replaceState(state, _, hash) {this.state=state;location.hash=hash}};
const S = {state:st, garage:{}, sd:{}, ga:{open:{},sub:'mine'}, wd:{who:'jason',sub:'clothing',cat:'shoes'}};
const slotOf = file => st.slots.find(x => x.file === file);
const ST = {}, ST_BACK = ['mine','props'], WD_STYLE_SET = new Set(['shoes']), wdActiveCat = () => S.wd.cat;
const main = {querySelector:()=>({dataset:{key:'g'}}),querySelectorAll:()=>[{dataset:{spot:'g:0'}}]};
const plan = {garages:[{pid:'g'}],spots:new Map()};
const gaPlan = () => plan, requestAnimationFrame = () => {};
let opened, sdToggleJson = () => {};
const sdOpen = (file,section,path) => {opened={file,section,path}};
eval(block('  const EDIT_HASH = ', '  function onState(st)') + `
  for (const [tab] of SECTIONS) {
    S.slot='sdimg_b'; S.tab=tab; writeEditorLocation();
    S.slot='sdimg_a'; S.tab='overview'; readEditorLocation(st);
    assert.equal(S.slot,'sdimg_b'); assert.equal(S.tab,tab); pendingLocation=null;
  }
  S.tab='wardrobe'; writeEditorLocation(); S.wd={}; readEditorLocation(st);
  assert.deepEqual(S.wd,{who:'jason',sub:'clothing',cat:'shoes'});
  S.tab='garage'; S.garage.sdimg_b={vehicles:[{key:'car1',spotId:'g:0'}]}; writeEditorLocation();
  delete S.garage.sdimg_b; readEditorLocation(st); resolveEditorLocation(); assert(pendingLocation);
  S.garage.sdimg_b={}; plan.spots.set('g:0',{id:'g:0',garage:{pid:'g'},car:{v:{key:'car1'}}});
  resolveEditorLocation(); assert(S.ga.open['sdimg_b:g:0']); assert.equal(S.ga.garageKey,'g');
  plan.spots.get('g:0').car.v.key='another'; readEditorLocation(st); resolveEditorLocation();
  assert(!S.ga.open['sdimg_b:g:0']);
  S.tab='data'; S.sd.sdimg_b={sections:[{hash:'abc'}],cur:{section:'abc',path:['a/?#',4],labels:['Messages',4],showJson:true}};
  writeEditorLocation(); S.sd.sdimg_b.cur=null; readEditorLocation(st); resolveEditorLocation();
  assert.deepEqual(opened,{file:'sdimg_b',section:'abc',path:['a/?#',4]}); assert(S.sd.sdimg_b.cur.showJson);
  sdToggleJson=undefined; readEditorLocation(st); resolveEditorLocation(); assert.equal(S.sd.sdimg_b.cur.showJson,false);
  S.slot='sdimg_a'; S.tab='overview';
  for (view of ['connect','signin','pair','download','send','help']) {
    readEditorLocation(st); assert.equal(S.slot,'sdimg_a');
  }
  view='edit'; st.job.status='running'; readEditorLocation(st); assert.equal(S.slot,'sdimg_a');
  st.job.status='idle';
  for (const hash of ['#usage','#wdx=SG2-J-test','#edit/fix?save=sdimg_b&session=old',
      '#edit/data?save=missing&session=one','#edit/garage?save=sdimg_c&session=one','#edit/unknown?save=sdimg_b&session=one']) {
    location.hash=hash; readEditorLocation(st); assert.equal(S.slot,'sdimg_a'); assert.equal(S.tab,'overview');
    if (!hash.startsWith(EDIT_HASH)) { writeEditorLocation(); assert.equal(location.hash,hash); }
  }
`);
"""
        subprocess.run(['node', '-e', script], cwd=pathlib.Path(__file__).resolve().parents[1], check=True)
