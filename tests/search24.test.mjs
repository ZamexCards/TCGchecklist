import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createCatalogue} from '../search/catalogue.mjs'
const data = JSON.parse(readFileSync(new URL('../data/search-index.json', import.meta.url)))
const db = createCatalogue(data)
const ids = q => db.findCards(q).map(r => r.card.id).sort()
const fields = {set:'BRS', number:'017', name:'Charizard V'}
function permutations(words) {
  if (!words.length) return [[]]
  return words.flatMap((w,i) => permutations(words.filter((_,j) => i !== j)).map(t => [w,...t]))
}
for (let mask=1; mask<=7; mask++) {
  const values = Object.fromEntries(Object.entries(fields).filter((_,i) => mask & (1<<i)))
  test(Object.keys(values).join(' + '), () => {
    const expected = ids(values)
    assert.ok(expected.includes('swsh9-017'))
    for (const order of permutations(Object.values(values)))
      assert.deepEqual(ids(order.join(' ')),expected,order.join(' '))
  })
}
test('aliases, punctuation and totals', () => {
  for (const q of ['brilliant stars, chariz #17 / 172','BRS-017','Charizard BRS 17','017 | Brilliant Stars'])
    assert.deepEqual(ids(q),['swsh9-017'],q)
  for (const q of ['PFD 234/091 Charizard ex','charizard ex - PAF - 234','234 Paldean Fates Charizard'])
    assert.deepEqual(ids(q),['sv04.5-234'],q)
  assert.deepEqual(ids('TG 1/TG30 BRS Flareon'),['swsh9tg-TG01'])
  assert.deepEqual(ids('SWSH 001'),ids({number:'SWSH001'}))
  assert.deepEqual(ids('152a'),ids({number:'152a'}))
})
test('contradictions, shared codes, games and punctuation', () => {
  for (const q of ['BRS 017 Pikachu','BRS 017/091','BRS 017 018','PFD BRS 017','', '   ', '#'])
    assert.deepEqual(ids(q),[],q)
  assert.deepEqual(ids({set:'PFD',query:'BRS 017'}),[])
  assert.deepEqual(ids('30C'),ids({set:'30C'}))
  assert.deepEqual(ids({query:'B2',game:'all'}),ids({set:'B2',game:'all'}))
  assert.deepEqual(ids('Porygon2'),ids({name:'Porygon2'}))
  assert.deepEqual(ids('Charizard ex'),ids({name:'Charizard ex'}))
  assert.deepEqual(ids('Mr. Mime'),ids({name:'Mr Mime'}))
})
test('all active cards are reachable in four combined free-text formats', () => {
  const sets = new Map(data.sets.map(s => [s.id,s]))
  for (const card of data.cards) {
    const {game, codes, name} = sets.get(card.setId)
    for (const q of [codes[0]+' '+card.number, codes[0]+' '+card.name,
      card.name+' '+card.number, name+' '+card.number+' '+card.name]) {
      assert.ok(db.search(q,{game}).some(r => r.card.id === card.id), card.id+' '+q)
    }
  }
})
