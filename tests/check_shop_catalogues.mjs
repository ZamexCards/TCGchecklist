// Run from the database checkout with the path to the preview's dist/cards folder.
import {readFileSync} from 'node:fs'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'

const base=resolve(process.argv[2] || '../shop/.sites-checkout/dist/cards')
const {createCatalogue,registerTranslations}=await import(pathToFileURL(resolve(base,'catalogue.js')))
const read=f=>JSON.parse(readFileSync(f))
const shop=f=>read(resolve(base,f))
const groups=shop('languages.json')
assert.deepEqual(groups.map(g=>g.map(v=>v[0])),read('data/language-links.json'))
registerTranslations(groups)
let total=0
for(const lang of ['en','ja','ko','zh-tw','zh-cn']){
  let data
  if(lang==='en'){
    data=shop('snapshot.json')
    assert.deepEqual(data,read('data/search-index.json'),'English fallback snapshot differs')
  }else{
    data=shop(lang+'/index.json')
    for(const f of ['index.json',...data.files]){
      assert.deepEqual(shop(lang+'/'+f),read('data/'+lang+'/catalogue/'+f),lang+'/'+f)
    }
    data.cards=data.files.flatMap(f=>shop(lang+'/'+f))
  }
  const db=createCatalogue(data)
  const physical=new Set(data.sets.filter(s=>s.game==='pokemon-tcg').map(s=>s.id))
  let count=0
  for(const c of data.cards){
    const hits=db.findCards({game:'pokemon-tcg',setId:c.setId,number:c.number,name:c.name})
    if(!physical.has(c.setId)){
      assert.equal(hits.length,0,c.id)
      continue
    }
    assert.ok(hits.some(r=>r.card.id===c.id),c.id)
    count++
  }
  total+=count
  console.log(lang,count)
}
assert.equal(total,read('data/quality-report.json').physical)
console.log('Physical cards',total,'language groups',groups.length)
