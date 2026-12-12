import { readFileSync as read, writeFileSync, mkdirSync, rmSync, cpSync } from 'node:fs'
import { dirname } from 'node:path'
import { marked } from 'marked'
import katex from 'katex'

const origin = 'https://conjectures.szefner.com'
const repo = 'https://github.com/lszefner/conjectures'
const entries = [
  ['erdos-203','Erdős #203','Composite shifts of powers of two and three','Exact maximum for eight primes'],
  ['erdos-273','Erdős #273','Covering systems with moduli p − 1','Conditional bound through 750,000'],
  ['erdos-629','Erdős #629','Bipartite list coloring','35 ≤ n(4) ≤ 40'],
  ['erdos-1056','Erdős #1056','Adjacent intervals with product one','Four separated factorial cuts'],
  ['erdos-1142','Erdős #1142','Prime differences from powers of two','Two blocks excluded'],
  ['erdos-1206','Erdős #1206','Distinct pair sums of cubes','Logarithmic density below 0.912234'],
  ['integer-rays','Quantum physics','Contextuality after removing a direction','Exact threshold at height four'],
  ['spectral-graphs','Graph theory','One graph bound, many inequalities','248 checks and 799 follow-up deductions'],
  ['triple-coverage','Combinatorics','How many triples can 80 tests cover?','Maximum between 5,520 and 6,434'],
  ['lehmer-totient','Lehmer','Totients of composite numbers','Restrictions for 37-smooth totients'],
  ['matrix-lifting','Algebra','Lifting commuting binary matrices','A criterion modulo four']
]
const text = file => read(file,'utf8')
function write(file, value) {
  mkdirSync(dirname('dist/'+file), {recursive:true})
  writeFileSync('dist/'+file, value)
}
rmSync('dist',{recursive:true,force:true})
cpSync('web','dist',{recursive:true})
const paths = []
const arrow = '<span class="arr" aria-hidden="true">→</span>'
function page(path, title, description, body) {
  if(path !== '404.html') paths.push(path)
  write(path.endsWith('.html') ? path : path+'index.html', '<!doctype html><html lang="en"><head><meta charset="utf-8">'+
    '<meta name="viewport" content="width=device-width, initial-scale=1"><title>'+title+' · Conjectures</title>'+
    '<meta name="description" content="'+description+'"><link rel="canonical" href="'+origin+'/'+path+'">'+
    '<link rel="icon" href="/mark.svg"><link rel="stylesheet" href="/style.css"><script defer src="/explore.js"></script></head>'+
    '<body><header><a class="brand" href="/"><img src="/mark.svg" width="31" height="31" alt="">Conjectures</a>'+
    '<nav><a href="/#problems">Problems</a><a href="'+repo+'">GitHub ↗</a></nav></header><main>'+body+'</main>'+
    '<footer><span>Research notes by Liam Szefner · AI-assisted</span><a href="'+repo+'/issues">Report an error ↗</a></footer></body></html>')
}
const grid = '<figure id="grid"><canvas width="120" height="120" aria-label="Each blue square marks an exponent pair with a known divisor. Both exponents run from 0 to 119." data-phases="'+text('evidence/203/certificate.json').trim()+'"></canvas>'+
  '<figcaption><div role="group" aria-label="Compare phase choices"><button aria-pressed="false">Start</button><button aria-pressed="true">Volas</button></div>'+
  '<output aria-live="polite">7,808 / 14,400</output></figcaption></figure>'
const toy = '<figure id="toy"><h3>Try three shifted primes</h3><p>Choose one remainder per modulus. Blue numbers are covered. The white numbers escape. This example repeats every 12 integers.</p>'+
  [4,6,12].map((n,i)=>'<label>mod '+n+'<select>'+Array.from({length:n},(_,j)=>'<option'+(j===i?' selected':'')+'>'+j+'</option>').join('')+'</select></label>').join('')+
  '<div class="cells" aria-hidden="true"></div><output aria-live="polite"></output><figcaption>This small example illustrates the question alone.</figcaption></figure>'
page('','Mathematical research notes','Explore six Erdős problems, quantum contextuality, spectral graph theory, triple coverage, Lehmer’s question and commuting matrices.',
  '<section class="hero"><div><a class="label" href="/erdos-203/">Erdős #203 &nbsp; / &nbsp; Number theory</a>'+
  '<h1>How much can<br> eight primes cover?</h1>'+
  '<p>Each blue square is a pair of exponents for which we can prove that 1 + m·2ᵏ·3ˡ is composite. With these eight primes, exactly <strong>7,808</strong> of the 14,400 pairs can be covered at once.</p>'+
  '<a class="cta" href="/erdos-203/">Explore the proof '+arrow+'</a></div>'+grid+'</section>'+
  '<section id="problems"><h2>Research index</h2><p>Eleven research notes. Each separates what was proved from what remains open.</p>'+
  entries.map(([slug,tag,name,result])=>'<a class="row" href="/'+slug+'/"><span>'+tag+'</span><strong>'+name+'</strong><span>'+result+'</span>'+arrow+'</a>').join('')+'</section>')
function article(slug, category, md, file, illustration='') {
  const title = md.split('\n')[0].slice(2)
  const math = []
  md = md.replace(/\$\$([\s\S]*?)\$\$|\$([^\n$]+)\$/g,(_,block,inline)=>{
    const value = katex.renderToString((block || inline).trim(), {displayMode:!!block,output:'mathml'})
    return 'FORMULA'+(math.push(value)-1)+'END'
  })
  let html = marked.parse(md).replace(/FORMULA(\d+)END/g,(_,idx)=>math[idx])
  html = html.replace(/href="(?:\.\.\/)?(evidence\/[^"]+)"/g,'href="'+repo+'/blob/main/$1"')
  if(file.startsWith('evidence')) html = html.replace(/href="([^/:"]+)"/g,'href="'+repo+'/blob/main/'+dirname(file)+'/$1"')
  html = html.replace(/<table>[\s\S]+?<\/table>/g,x=>'<div class="scroll">'+x+'</div>')
  if(illustration) html = html.replace('<h2>',illustration+'<h2>')
  page(slug+'/', title, category+' · '+title, '<article><a class="label" href="/#problems">← Research index</a>'+html+
    '<div class="links"><a href="'+repo+'/blob/main/'+file+'">View source ↗</a><a href="/#problems">All notes '+arrow+'</a></div></article>')
}
for(const [slug,tag] of entries) {
  const file = 'notes/'+slug+'.md'
  let md = text(file)
  if(slug==='erdos-203') md = md.replace('../evidence/203/README.md','/erdos-203/proof/').replace('../evidence/203/signed.md','/erdos-203/signed/')
  if(slug==='erdos-273'||slug==='erdos-1206') md = md.replace('../evidence/'+slug.slice(6)+'/proof.md','/'+slug+'/proof/')
  article(slug,tag,md,file,slug==='erdos-203'?grid:slug==='erdos-273'?toy:'')
}
for(const [id,file] of [[203,'README.md'],[203,'signed.md'],[273,'proof.md'],[1206,'proof.md']]){
  const source = 'evidence/'+id+'/'+file
  article('erdos-'+id+(file==='signed.md'?'/signed':'/proof'),'Erdős #'+id,text(source)+'\n\n[Return to the research note](/erdos-'+id+'/)',source)
}
page('404.html','Page not found','Page not found','<article><h1>Page not found</h1><a href="/#problems">Browse the research index →</a></article>')
write('sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+paths.map(p=>'<url><loc>'+origin+'/'+p+'</loc></url>').join('')+'</urlset>')
write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+origin+'/sitemap.xml\n')
