// Run with node --test tests/topics.test.cjs. No packages, network or browser needed.
const test = require('node:test')
const assert = require('node:assert/strict')
const { spawnSync } = require('node:child_process')
const kit = require('../docs/topics/topic')
const terms = require('../docs/topics/terms')
const binaural = terms.find(t => t.iri.endsWith('#techBinauralBeats'))
const monaural = terms.find(t => t.iri.endsWith('#techMonauralBeats'))
const options = { type: 'Article', url: 'https://example.org/tones', title: 'Two tones' }
const check = (text, term = binaural) => kit.check(text, term, terms).state
const wrapper = about => JSON.stringify({ '@context': 'https://schema.org', about })

test('a build can fail on an omitted or swapped topic without fetching a page', () => {
  const command = require.resolve('../scripts/check-topic.cjs')
  const run = (input, iri = binaural.iri) =>
    spawnSync(process.execPath, [command, iri], { input, encoding: 'utf8' }).status
  assert.equal(run(kit.page(binaural, options)), 0)
  assert.equal(run(kit.page(monaural, options)), 1)
  assert.equal(run(wrapper(undefined)), 1)
  assert.equal(run(kit.page(binaural, options), 'unknown'), 2)
})

test('every release term has one identifier and a term detail path', () => {
  assert.equal(terms.length, 39)
  assert.equal(new Set(terms.map(t => t.iri)).size, terms.length)
  for (const t of terms) {
    assert.match(t.path, /^terms\/[a-f0-9]{64}\.json$/)
    assert.match(t.iri, /^https:\/\/w3id\.org\/sstim\/vocab#tech\w+$/)
    assert.ok(t.label && t.definition)
  }
})

test('all fields and all three script types match exactly one technique each', () => {
  for (const t of terms) {
    const tags = ['Article', 'SoftwareSourceCode', 'WebPage'].map(type => {
      const tag = kit.page(t, { ...options, type })
      const obj = JSON.parse(tag.split('\n').slice(1,-1).join('\n'))
      assert.equal(obj['@type'], type)
      assert.equal(obj.about['@id'], t.iri)
      assert.equal(obj.about['@type'], 'DefinedTerm')
      assert.equal(obj.name, options.title)
      assert.equal(obj.url, options.url)
      return tag
    })
    for (const tag of [kit.field(t), ...tags]) {
      assert.deepEqual(terms.filter(other => check(tag, other) === 'match'), [t])
    }
  }
})

test('live audiojs topic values distinguish two similar examples despite different display names', () => {
  const item = { '@id': binaural.iri, '@type': 'DefinedTerm', name: 'Binaural beats' }
  assert.equal(check(wrapper(item)), 'match')
  assert.equal(check(wrapper(item), monaural), 'different')
  const mixed = { ...item, '@id': monaural.iri, name: 'Monaural beats' }
  assert.equal(check(wrapper(mixed)), 'different')
  assert.equal(check(wrapper(mixed), monaural), 'match')
  assert.equal(check(wrapper([mixed, item])), 'match')
})

test('missing, misnamed, malformed and unsupported records cannot register a match', () => {
  assert.equal(check(''), 'empty')
  for (const invalid of [undefined, 'Binaural beats', null, [], {}, { name: binaural.iri }]) {
    assert.equal(check(wrapper(invalid)), 'missing')
  }
  assert.equal(check(wrapper({ '@id': binaural.iri + 's' })), 'unknown')
  assert.equal(check('{"about":,}'), 'invalid')
  for (const unsupported of [
    JSON.stringify({ '@context': 'https://example.org/', about: { '@id': binaural.iri } }),
    wrapper({ '@context': null, '@id': binaural.iri }),
    '{"@graph":[]}', '[]', 'null', '<html>Document</html>',
    '<script type="application/ld+json">{}</script><script type="application/ld+json">{}</script>',
  ]) assert.equal(check(unsupported), 'unsupported')
})

test('rejects unusable URLs, invalid types, embedded credentials and empty titles', () => {
  for (const url of ['relative', 'data:text/plain,abc', 'https://me:pw@example.org', 'https://bad url']) {
    assert.throws(() => kit.page(binaural, { ...options, url }), /URL/)
  }
  assert.throws(() => kit.page(binaural, { ...options, type: 'Thing' }), /type/)
  assert.throws(() => kit.page(binaural, { ...options, title: '   ' }), /title/)
})

test('special characters stay text when embedded into an HTML page', () => {
  const title = 'Two “tones” </ScRiPt> <b>10 Hz</b> & "strings"'
  const tag = kit.page(binaural, { ...options, title })
  assert.equal(tag.match(/</g).length, 2)
  assert.equal(JSON.parse(tag.split('\n').slice(1,-1).join('\n')).name, title)
  assert.equal(check(tag), 'match')
})
