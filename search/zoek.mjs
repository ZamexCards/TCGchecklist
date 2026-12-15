import {loadCatalogue} from './catalogue.mjs'
const $ = id => document.getElementById(id)
const form = document.querySelector('form')
const dialog = document.querySelector('dialog')
const nav = document.querySelector('nav')
const fields = ['query','set','number','name','series','game']
const limit = 24
const format = n => n.toLocaleString('nl-NL')
const label = ({card,set}) => [set.official || set.id, card.number + '/' + set.printedTotal].join(' · ')
const modes = {
  catalogue_image:'Catalogusafbeelding',
  reverse_overlay:'Voorbeeld met glanseffect op de basiskaart.',
  reference_only:'Alleen ter referentie. Voor deze uitvoering ontbreekt een eigen afbeelding.'
}
let db, results = [], page = 1, active
function text(tag, value) {
  const element = document.createElement(tag)
  element.textContent = value
  return element
}
function showVariant() {
  const {card} = active
  const key = $('variant').value
  const [name,mode,path] = card.variants[key]
  $('large').alt = card.name + ' · ' + (mode === 'reference_only' ? 'basiskaart' : name)
  $('large').src = path || card.image
  $('preview').classList.toggle('shine',mode === 'reverse_overlay')
  $('note').textContent = modes[mode]
  const url = new URL(location.href)
  url.searchParams.set('card',card.id)
  url.searchParams.set('variant',key)
  $('link').href = url
}
$('large').onerror = () => {
  $('preview').classList.remove('shine')
  $('note').textContent = 'De afbeelding kon niet worden geladen.'
}
function openCard(result, key) {
  active = result
  const {card,set} = result
  $('title').textContent = card.name
  $('category').textContent = set.series
  $('subtitle').textContent = set.name + ' · ' + label(result)
  $('variant').replaceChildren(...Object.entries(card.variants).map(([id,[name]]) => new Option(name,id)))
  if (Object.hasOwn(card.variants,key)) $('variant').value = key
  showVariant()
  dialog.showModal()
  dialog.scrollTop = 0
}
$('variant').onchange = showVariant
$('close').onclick = () => dialog.close()
dialog.onclose = () => writeURL()
function tile(result) {
  const {card,set} = result
  const button = document.createElement('button')
  button.className = 'tile'
  button.dataset.id = card.id
  const img = new Image()
  img.loading = 'lazy'
  img.alt = ''
  img.onerror = () => { img.alt = 'Afbeelding niet beschikbaar' }
  img.src = card.image
  const count = Object.keys(card.variants).length
  button.append(img,text('b',label(result)),text('strong',card.name),text('small',set.name),
    text('span',count === 1 ? Object.values(card.variants)[0][0] : count + ' uitvoeringen'))
  button.onclick = () => openCard(result)
  return button
}
function writeURL() {
  const params = new URLSearchParams()
  for (const id of fields) if ($(id).value.trim()) params.set(id,$(id).value.trim())
  if (page > 1) params.set('page',page)
  history.replaceState(null,'','?' + params)
}
function render() {
  const count = results.length
  const pages = Math.ceil(count / limit)
  page = Math.max(1,Math.min(pages,page))
  const start = (page-1)*limit
  const visible = results.slice(start,start+limit)
  $('status').textContent = count ? format(count)+(count === 1 ? ' kaart' : ' kaarten') : 'Geen kaarten gevonden. Controleer de set, naam of het nummer.'
  $('range').textContent = count ? (start+1)+'–'+(start+visible.length)+' van '+format(count) : ''
  $('grid').replaceChildren(...visible.map(tile))
  nav.hidden = pages <= 1
  $('prev').disabled = page === 1
  $('next').disabled = page === pages
  $('page').textContent = page+' / '+pages
  writeURL()
}
function run(n = 1) {
  if (!db) return
  const opts = Object.fromEntries(fields.filter(id => $(id).value.trim()).map(id => [id,$(id).value.trim()]))
  results = db.findCards(opts)
  page = n
  render()
}
for (const [id,delta] of [['prev',-1],['next',1]]) $(id).onclick = () => {
  page += delta
  render()
  document.querySelector('.heading').scrollIntoView()
}
form.onsubmit = e => { e.preventDefault(); run() }
$('game').onchange = () => run()
document.querySelectorAll('.examples button').forEach(button => {
  button.onclick = () => {
    form.reset()
    $('query').value = button.id === 'reset' ? '' : button.textContent
    run()
  }
})
const params = new URLSearchParams(location.search)
for (const field of fields) if (params.has(field)) $(field).value = params.get(field)
if (!$('game').value) $('game').selectedIndex = 0
if (!params.size) $('query').value = 'Charizard'
document.querySelector('details').open = fields.slice(1,-1).some(id => $(id).value)
try {
  db = await loadCatalogue()
  run(parseInt(params.get('page'),10) || 1)
  const cardId = params.get('card')
  const target = cardId && results.find(r => r.card.id === cardId)
  if (target) openCard(target,params.get('variant'))
} catch (error) {
  $('status').textContent = 'Laden mislukt. Vernieuw de pagina om opnieuw te proberen.'
  console.error(error)
}
