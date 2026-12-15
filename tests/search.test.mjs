import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createCatalogue} from '../search/catalogue.mjs'

const data = JSON.parse(readFileSync(new URL('../data/search-index.json', import.meta.url)))
const search = createCatalogue(data)
const ids = opts => search.findSets(opts).map(s => s.id)

test('every set is reachable through its name, series and every code', () => {
  for (const s of data.sets) {
    for (const set of [s.name, ...s.codes, ...s.aliases])
      assert.ok(ids({set, game:s.game}).includes(s.id), set)
    for (const series of [s.series, s.seriesId])
      assert.ok(ids({series, game:s.game}).includes(s.id), series)
  }
})
test('aliases, abbreviations and shared codes', () => {
  assert.deepEqual(ids({set:' BRS '}), ['swsh9','swsh9tg'])
  assert.deepEqual(ids({set:'BRS:TG'}), ['swsh9tg'])
  for (const set of ['brilliant stars', 'SWSH9']) assert.deepEqual(ids({set}), ['swsh9'])
  for (const set of ['pfd','PAF','Paldean Fates','SV04.5']) assert.deepEqual(ids({set}), ['sv04.5'])
  assert.deepEqual(ids({set:'30C'}).sort(), ['30th','30th-c'])
  assert.equal(ids({set:'B2',game:'all'}).length, 2)
  assert.deepEqual(ids({set:'B2'}), ['base4'])
  assert.ok(ids({series:'Sword and Shield'}).includes('swsh9'))
  assert.deepEqual(ids({set:'BRS',series:'Scarlet & Violet'}), [])
  assert.deepEqual(ids({set:'!!'}), [])
})
const cards = opts => search.findCards(opts).map(r => r.card.id)
test('numbers, leading zeros, printed totals and letters', () => {
  for (const number of [17, '017', '#17', '017/172'])
    assert.deepEqual(cards({set:'BRS',number}), ['swsh9-017'])
  assert.deepEqual(cards({set:'BRS',number:'017/173'}), [])
  assert.deepEqual(cards({set:'BRS',number:'tg1/tg30'}), ['swsh9tg-TG01'])
  assert.deepEqual(cards({set:'PFD',number:'234/091'}), ['sv04.5-234'])
  assert.ok(cards({number:'swsh 1'}).includes('swshp-SWSH001'))
  assert.ok(cards({number:'152A'}).includes('sm9-152a'))
  assert.ok(!cards({number:'152'}).includes('sm9-152a'))
  assert.ok(cards({number:'!'}).includes('exu-!'))
  assert.deepEqual(cards({number:'?'}), cards({number:'%3F'}))
  for (const number of ['#','/12','1/','1/2/3']) assert.deepEqual(cards({number}), [])
})
test('card names, partial matches, accents and punctuation', () => {
  assert.equal(search.findCards({name:'charizard'})[0].card.name, 'Charizard')
  assert.ok(cards({name:'CHARIZ',set:'PFD'}).includes('sv04.5-234'))
  assert.ok(cards({name:'Mr Mime'}).length)
  assert.ok(cards({name:'Flabebe'}).length)
  assert.equal(cards({name:'notapokemonxyz'}).length,0)
  assert.ok(cards({name:'Nidoran♀'}).every(id => !cards({name:'Nidoran♂'}).includes(id)))
})
test('all numbers round-trip with the original identity', () => {
  const games = new Map(data.sets.map(s => [s.id,s.game]))
  const groups = new Map()
  for (const c of data.cards) {
    if (!groups.has(c.number)) groups.set(c.number,new Set(cards({number:c.number,game:'all'})))
    assert.ok(groups.get(c.number).has(c.id), c.id)
  }
  assert.ok(search.findCards().every(r => games.get(r.card.setId) === 'pokemon-tcg'))
})
