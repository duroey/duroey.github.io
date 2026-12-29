// Render with the same portrait and palette as the reading view.
const {readFileSync} = require('node:fs')
const {join} = require('node:path')
const photo = readFileSync(join(__dirname, 'docs/assets/duroey.jpg')).toString('base64')

process.stdout.write(`<svg width="1200" height="630" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <rect width="1200" height="630" fill="#fcfbf8"/>
  <defs><clipPath id="portrait"><circle cx="169" cy="171" r="78"/></clipPath></defs>
  <image x="91" y="93" width="156" height="156" clip-path="url(#portrait)" xlink:href="data:image/jpeg;base64,${photo}"/>
  <g font-family="Georgia,serif" fill="#202520">
    <text x="275" y="202" font-size="97" font-weight="bold" letter-spacing="-3">duroey</text>
    <text x="96" y="352" font-size="56">Voice interfaces and personal AI</text>
    <text x="96" y="429" font-size="47" fill="#146756">MyType, DSH Study Tree &amp; other projects</text>
  </g>
  <path d="M96 490H1104" stroke="#c4cec4" stroke-width="2"/>
  <text x="96" y="553" font-size="32" font-family="sans-serif" fill="#5c675f">duroey.github.io</text>
</svg>`)
