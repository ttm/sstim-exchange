// A deliberately small Schema.org pattern. No context fetches or HTML execution.
const TopicKit = (() => {
  const pageTypes = ['Article', 'SoftwareSourceCode', 'WebPage']
  const schema = /^https?:\/\/schema\.org\/?$/
  const script = /^<script\s+type\s*=\s*(["'])application\/ld\+json\1\s*>([\s\S]*?)<\/script\s*>$/i
  const isObject = value => value !== null && typeof value === 'object' && !Array.isArray(value)

  // A literal closing script tag inside a title would end an HTML data block.
  const encode = value => JSON.stringify(value, null, 2).replaceAll('<', '\\u003c')

  function topic(term) {
    return { '@type': 'DefinedTerm', '@id': term.iri, name: term.label }
  }

  function field(term) {
    return '"about": ' + encode(topic(term))
  }

  function page(term, { type, title, url }) {
    if (!pageTypes.includes(type)) throw new Error('Choose a page type.')
    if (!title.trim()) throw new Error('Enter the title visitors see on the page.')
    let parsed
    try { parsed = new URL(url.trim()) } catch { /* report one actionable error below */ }
    if (!parsed || !['https:', 'http:'].includes(parsed.protocol) || parsed.username || parsed.password ||
        !/^https?:\/\/[^/\s]/i.test(url.trim()) || /[\s\\]/.test(url.trim())) {
      throw new Error('Use an absolute http or https page URL without credentials or spaces.')
    }
    const data = { '@context': 'https://schema.org', '@type': type, name: title.trim(),
                   url: parsed.href, about: topic(term) }
    return '<script type="application/ld+json">\n' + encode(data) + '\n</script>'
  }

  function check(input, expected, terms) {
    const text = input.trim()
    const block = text.match(script)
    const fragment = !block && /^"about"\s*:/.test(text)
    if (!text) return { state: 'empty', message: 'Paste a topic field or a single JSON-LD object.' }
    if (text.startsWith('<') && (!block || /<\/script\b/i.test(block[2]))) {
      return { state: 'unsupported', message: 'Paste just the JSON inside one JSON-LD script, without surrounding HTML.' }
    }
    let record
    try { record = JSON.parse(block ? block[2] : fragment ? '{' + text + '}' : text) }
    catch { return { state: 'invalid', message: 'This is not valid JSON. Check quotes, braces and trailing commas.' } }

    if (!isObject(record) || '@graph' in record || (fragment && Object.keys(record).length !== 1) ||
        (!fragment && (typeof record['@context'] !== 'string' || !schema.test(record['@context'])))) {
      return { state: 'unsupported', message: 'Use one object with the https://schema.org context, or paste just its "about" field.' }
    }
    if (!('about' in record)) return { state: 'missing', message: 'This object has no “about” field. Add the field shown above.' }
    const topics = Array.isArray(record.about) ? record.about : [record.about]
    if (topics.some(t => isObject(t) && '@context' in t)) {
      return { state: 'unsupported', message: 'This checker cannot interpret a custom context inside “about”.' }
    }
    const ids = topics.filter(isObject).map(t => t['@id']).filter(id => typeof id === 'string' && id.trim())
    if (!ids.length) return { state: 'missing', message: 'No topic identifier found. A name alone cannot be matched. Use an “@id” inside “about”.' }

    const found = terms.filter(t => ids.includes(t.iri))
    const names = found.map(t => t.label).join(', ')
    if (!ids.includes(expected.iri)) {
      return found.length
        ? { state: 'different', message: 'Different topic. Found ' + names + '. You selected ' + expected.label + '.' }
        : { state: 'unknown', message: 'No matching SSTIM 0.22.0 technique. Check the full identifier, including the spelling after #.' }
    }
    return { state: 'match', message: 'Identifier matches ' + expected.label + '.' +
      (fragment ? ' This is a field only. Check the complete record after inserting it.' : '') +
      (topics.length > 1 ? ' Other entries in “about” were not checked for accuracy.' : '') }
  }
  return { field, page, check }
})()

if (typeof module !== 'undefined') module.exports = TopicKit
