// Run the actual inline script with minimal DOM stand-ins. No browser layout is simulated.
const assert=require('node:assert/strict'),fs=require('node:fs')
const elements={}
function element(){return {value:'',style:{},setAttribute(){},children:[],append(n){this.children.push(n)},add(n){this.append(n)},replaceChildren(n){this.children=n?[n]:[]},click(){this.onclick()}}}
const document={getElementById:id=>elements[id]??=element(),createElement:element}
function Option(text,value){this.text=text;this.value=value}
const code=fs.readFileSync(__dirname+'/index.html','utf8').split('<script>').at(-1).split('</script>')[0]
eval(code+`
assert.equal(filtered.length,192)
el('month').value='2026-02';render();assert.equal(filtered.length,16)
el('product').value='Denim';render();assert(filtered.every(r=>r.item==='Denim')&&filtered.length)
load([head,'2026-02-28,A,"Coat, long",2,100.25,125.25','2026-03-01,B,Hat,1,20,10'].join('\\n'),'test')
assert.equal(filtered.reduce((a,r)=>a+r.g,0),4000)
assert.equal(filtered.reduce((a,r)=>a+r.s,0),26050)
el('query').value='coat';render();assert.equal(filtered.length,1)
download=lines=>{assert.equal(parseCSV(lines.join('\\n'))[0].item,'Coat, long')}
el('save').click()
for(let bad of ['2026-02-30,A,X,1,2,3','2026-01-01,=cmd,X,1,1,1','2026-01-01,A,X,-2,0,0'])assert.throws(()=>load(head+'\\n'+bad))
assert.equal(filtered[0].g,5000)
load(head+'\\n2026-01-01,A,X,2,5,0');assert.equal(filtered[0].g,-1000)
assert.equal(el('stats').children[2].children[1].textContent,'—')
console.log('All checks passed')
`)
