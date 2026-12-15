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

  function findSets({setId, set = '', series = '', game = 'pokemon-tcg'} = {}) {
    const term = fold(set), group = fold(series)
    if ((set && !term) || (series && !group)) return []
    const eligible = sets.filter(s => (!setId || s.set.id === setId) && (game === 'all' || game === s.set.game) &&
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
    if (typeof options === "string") return search(options)
    if (options.query != null) {
      const {query, ...filters} = options
      return search(query, filters)
    }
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
  const setTerms = new Set(sets.flatMap(s => [s.name, ...s.codes]))
  const cardNames = new Set(data.cards.map(c => fold(c.name)))
  const prefixes = new Set([...byNumber.keys()].map(k => k.match(/^[a-z]+(?=\d)/)?.[0]).filter(Boolean))
  const numeric = /^(?:#?(?:[a-z]*\d+[a-z]*|[!?]|%3f))(?:\/[a-z]*\d+)?$/i

  function search(query, filters = {}) {
    const input = String(query ?? '').normalize('NFKC').trim()
      .replace(/\s*\/\s*/g, '/').replace(/#\s+/g, '#')
      .replace(/[,;|]+|\s+[-–—]\s+/g, ' ')
      .replace(/\b([a-z]+)-(\d+[a-z]*)\b/gi, (whole, code, num) =>
        setTerms.has(fold(code)) ? code + ' ' + num : whole)
    if (!input.trim()) return []
    const words = input.trim().split(/\s+/)
    const {game, series} = filters
    const candidates = []
    // Match complete set names before abbreviations contained in them.
    for (let i = 0; i < words.length; i++) {
      for (let end = i + 1; end <= Math.min(words.length, i + 12); end++) {
        const value = words.slice(i, end).join(' ')
        const term = fold(value)
        if (!setTerms.has(term) || /[#/]/.test(value)) continue
        if (words.length === 1 && (/^\d+$/.test(term) ||
            (cardNames.has(term) && value !== value.toUpperCase()))) continue
        if (term === 'ex' && i > 0 && !numeric.test(words[i-1])) continue
        candidates.push({value, i, length:end-i, score:term.length})
      }
    }
    candidates.sort((a,b) => b.score-a.score)
    // A number can itself be a valid set code (SV10) or a name (151).
    // Only keep interpretations that actually exist in the requested set.
    const restrict = matches => {
      if (!filters.setId && !filters.set && !filters.name && filters.number == null) return matches
      const allowed = new Set(findCards(filters).map(r => r.card.id))
      return matches.filter(r => allowed.has(r.card.id))
    }
    const resolved = new Map()
    const fullName = fold(input)
    if (cardNames.has(fullName) && !(setTerms.has(fullName) && input === input.toUpperCase()))
      for (const hit of findCards({game, series, name:input})) resolved.set(hit.card.id, hit)
    // Preserve names containing a set name, e.g. Antique Armor Fossil.
    for (let j = 0; j < words.length; j++) {
      const token = words[j]
      if (!byNumber.has(numberKey(token.split('/')[0].replace(/^#/, '')))) continue
      const name = words.filter((_,k) => k !== j).join(' ')
      if (!cardNames.has(fold(name)) || (setTerms.has(fold(name)) && name === name.toUpperCase())) continue
      for (const hit of findCards({game, series, name, number:token}))
        resolved.set(hit.card.id, hit)
    }
    for (const candidate of candidates) {
      const rest = words.filter((_,j) => j < candidate.i || j >= candidate.i + candidate.length)
      const remainingName = rest.join(' ')
      if (cardNames.has(fold(remainingName))) {
        for (const hit of findCards({game, series, set:candidate.value, name:remainingName}))
          resolved.set(hit.card.id, hit)
      }
      for (let j = 0; j < rest.length; j++) {
        const token = rest[j]
        if (!byNumber.has(numberKey(token.split('/')[0].replace(/^#/, '')))) continue
        const name = rest.filter((_,k) => k !== j).join(' ')
        if (name && !fold(name)) continue
        const hits = findCards({game, series, set:candidate.value, number:token, name})
        for (const hit of hits) resolved.set(hit.card.id, hit)
      }
    }
    if (resolved.size) return restrict([...resolved.values()])
    const selected = candidates.find(c => !/^\d+$/.test(fold(c.value)) &&
      (!cardNames.has(fold(c.value)) || c.value === c.value.toUpperCase()))
    if (selected) words.splice(selected.i, selected.length)
    let number = ''
    for (let i = 0; i < words.length; i++) {
      let token = words[i]
      if (prefixes.has(token.toLowerCase()) && /^\d/.test(words[i+1] ?? '')) {
        token += words.splice(i+1, 1)[0]
      }
      if (!numeric.test(token) || (cardNames.has(fold(token)) && !token.startsWith('#'))) continue
      if (number) return []
      number = token
      words.splice(i--, 1)
    }
    const name = words.join(' ')
    if (!selected && !number && !fold(name)) return []
    return restrict(findCards({game, series, set:selected?.value, name, number}))
  }
  return {findSets, findCards, search}
}
