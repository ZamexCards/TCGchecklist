import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {createCatalogue} from '../search/catalogue.mjs'
const data = JSON.parse(readFileSync(new URL('../data/search-index.json', import.meta.url)))
const db = createCatalogue(data)
const sets = new Map(data.sets.map(s => [s.id,s]))
test('set ID and number match only corresponding cards in the same game', () => {
  for (const card of data.cards) {
    const {game} = sets.get(card.setId)
    const rows = db.findCards({game,setId:card.setId,number:card.number})
    assert.ok(rows.some(x => x.card.id===card.id),card.id)
    assert.ok(rows.every(x => x.set.game===game && x.set.id===card.setId),card.id)
  }
})
test('unambiguous examples produce only the intended result', () => {
  for (const [q,id] of [['BRS 017','swsh9-017'],['PFD 234 Charizard ex','sv04.5-234'],
    ['TG01 BRS','swsh9tg-TG01'],['Ho-Oh CRI','me04-010'],['BRS 017 Pikachu',null],
    ['BRS 017/173',null],['BRS 017 018',null]]) {
    assert.deepEqual(db.search(q).map(r=>r.card.id),id ? [id] : [],q)
  }
})
