// scratch: strip a saved lines.bookmaker.eu page to text and print the part around the named teams
const fs = require('fs'), path = require('path')
const [file, ...names] = process.argv.slice(2)
const h = fs.readFileSync(path.resolve(__dirname, file), 'utf8')
const t = h.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<style[\s\S]*?<\/style>/g, '').replace(/<[^>]+>/g, ' ').replace(/&nbsp;|&#160;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ')
const built = (h.match(/(Last updated|Updated|Generated)[^<]{0,80}/i) || [])[0]
console.log(`== ${file} text ${t.length} chars ${built ? '| ' + built : ''}`)
for (const n of names) {
  const i = t.indexOf(n)
  console.log(`-- ${n}: ${i < 0 ? 'NOT FOUND' : t.slice(Math.max(0, i - 120), i + 420)}`)
}
