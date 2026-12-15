const fold = value => String(value ?? '').normalize('NFKD').toLowerCase()
  .replace(/\p{M}/gu, '').replace(/&/g, 'and').replace(/[^\p{L}\p{N}♂♀]/gu, '')

export async function loadCatalogue(url = new URL('../data/search-index.json', import.meta.url)) {
  const response = await fetch(url)
  if (!response.ok) throw new Error('Zoekindex niet beschikbaar (' + response.status + ')')
  return createCatalogue(await response.json())
}

export function createCatalogue(data) {
  if (data.version !== 1) throw new Error('Onbekende zoekindex')
  const sets = data.sets.map(set => ({
    set, name: fold(set.name), series: fold(set.series), seriesId: fold(set.seriesId),
    codes: set.codes.map(fold)
  }))

  function findSets({set = '', series = '', game = 'pokemon-tcg'} = {}) {
    const term = fold(set), group = fold(series)
    if ((set && !term) || (series && !group)) return []
    const eligible = sets.filter(s => (game === 'all' || game === s.set.game) &&
      (!group || s.seriesId === group || s.series.includes(group)))
    if (!term) return eligible.map(s => s.set)
    const exact = eligible.filter(s => s.codes.includes(term) || s.name === term)
      .sort((a,b) => Number(fold(b.set.official) === term) - Number(fold(a.set.official) === term))
    return (exact.length ? exact : eligible.filter(s => s.name.includes(term))).map(s => s.set)
  }
  const numberKey = value => {
    const raw = String(value).trim()
    if (raw === '!' || raw === '?') return raw
    if (raw.toUpperCase() === '%3F') return '?'
    return fold(raw).replace(/[0-9]+/g, n => n.replace(/^0+(?=\d)/, ''))
  }
  const bySet = new Map(sets.map(({set}) => [set.id, []]))
  const byNumber = new Map()
  for (const card of data.cards) {
    const row = {card, name: fold(card.name), number: numberKey(card.number)}
    bySet.get(card.setId).push(row)
    if (!byNumber.has(row.number)) byNumber.set(row.number, [])
    byNumber.get(row.number).push(row)
  }

  function findCards(options = {}) {
    const {name = '', number = ''} = options
    const text = fold(name)
    const parts = String(number).trim().replace(/^#\s*/, '').split('/')
    const key = numberKey(parts[0])
    if ((name && !text) || (String(number) && !key) || parts.length > 2 ||
        (parts.length === 2 && !numberKey(parts[1]))) return []
    const selected = findSets(options).filter(s => parts.length === 1 ||
      numberKey(parts[1]) === numberKey(s.printedTotal) ||
      numberKey(parts[1]) === key.replace(/\d+$/, '') + numberKey(s.printedTotal))
    const allowed = new Map(selected.map(s => [s.id, s]))
    const rows = key ? byNumber.get(key) ?? [] : selected.flatMap(s => bySet.get(s.id))
    const exact = [], partial = []
    for (const row of rows) {
      const set = allowed.get(row.card.setId)
      if (!set || !row.name.includes(text)) continue
      const matches = !text || row.name === text ? exact : partial
      matches.push({card: row.card, set})
    }
    return exact.concat(partial)
  }
  return {findSets, findCards}
}
