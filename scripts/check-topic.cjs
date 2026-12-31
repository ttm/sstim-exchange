// Check a single JSON-LD script, object or topic field on standard input.
'use strict'
const { readFileSync } = require('node:fs')
const terms = require('../docs/topics/terms')
const { check } = require('../docs/topics/topic')
const args = process.argv.slice(2)
const expected = terms.find(t => t.iri === args[0])
if (!expected || args.length !== 1 || process.stdin.isTTY) {
  console.error('Usage: node scripts/check-topic.cjs "https://w3id.org/sstim/vocab#techBinauralBeats" < record.jsonld')
  process.exitCode = 2
} else {
  const result = check(readFileSync(0, 'utf8'), expected, terms)
  console.log(result.message)
  process.exitCode = result.state === 'match' ? 0 : 1
}
