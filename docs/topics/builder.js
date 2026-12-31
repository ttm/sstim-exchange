'use strict'

const byId = id => document.getElementById(id)
const select = byId('technique')
const reference = 'https://w3c-cg.github.io/sstim/api/v1/releases/0.22.0/'
const audio = {
  binaural: { '@type': 'DefinedTerm', '@id': 'https://w3id.org/sstim/vocab#techBinauralBeats', name: 'Binaural beats' },
  monaural: { '@type': 'DefinedTerm', '@id': 'https://w3id.org/sstim/vocab#techMonauralBeats', name: 'Monaural beats' },
}
for (const term of techniques) select.add(new Option(term.label, term.iri))
select.value = audio.binaural['@id']
const current = () => techniques.find(t => t.iri === select.value)

function check() {
  const { state, message } = TopicKit.check(byId('input').value, current(), techniques)
  byId('report').dataset.state = state
  byId('report').textContent = message
}

function render() {
  const term = current()
  const full = document.querySelector('input[name=mode]:checked').value === 'page'
  byId('source').href = reference + term.path
  byId('description').textContent = term.definition
  byId('details').hidden = !full
  byId('help').textContent = full
    ? 'Place this script in the page head. Use the existing field option if you already describe this page in JSON-LD.'
    : 'Add this field to your Schema.org object, with a comma between fields. If “about” exists, add the term to its list instead of repeating the key.'
  byId('format').textContent = full ? 'HTML' : 'JSON field'
  byId('feedback').textContent = ''
  let markup = ''
  try {
    markup = full ? TopicKit.page(term, {
      type: byId('type').value, title: byId('title').value, url: byId('url').value,
    }) : TopicKit.field(term)
  } catch (error) {
    byId('feedback').textContent = error.message
  }
  byId('result').textContent = markup
  byId('copy').disabled = byId('use').disabled = !markup
  check()
}

function tryText(text) {
  byId('input').value = text
  check()
  byId('input').focus({ preventScroll: true })
  byId('check').scrollIntoView({ block: 'center' })
}

byId('use').onclick = () => tryText(byId('result').textContent)
byId('example').onclick = () => {
  const alternate = current().iri === audio.binaural['@id'] ? 'monaural' : 'binaural'
  byId(alternate).click()
}
for (const [id, topic] of Object.entries(audio)) {
  byId(id).onclick = () => tryText('"about": ' + JSON.stringify(topic, null, 2))
}
byId('copy').onclick = async () => {
  const code = byId('result')
  const markup = code.textContent
  try {
    await navigator.clipboard.writeText(markup)
    if (markup === code.textContent) byId('feedback').textContent = 'Copied to clipboard.'
  } catch {
    const range = document.createRange()
    range.selectNodeContents(code)
    const selection = getSelection()
    selection.removeAllRanges()
    selection.addRange(range)
    byId('feedback').textContent = 'Markup selected. Use your device’s Copy command.'
  }
}
byId('input').addEventListener('input', check)
document.querySelector('.builder').addEventListener('input', render)
render()
