const grid = document.querySelector('#grid')
if (grid) {
  const canvas = grid.querySelector('canvas')
  const ctx = canvas.getContext('2d')
  const phases = JSON.parse(canvas.dataset.phases)
  const buttons = grid.querySelectorAll('button')
  function draw(selected) {
    const cells = new Uint8Array(120*120)
    const primes = [5,7,11,13,31,41,61,241]
    primes.forEach((p,i) => {
      let x = 1
      for(let k=0;k<120;k++){
        let y = x
        for(let l=0;l<120;l++){
          if(y === (selected ? phases[i] : 1)) cells[120*l+k] = 1
          y = y*3%p
        }
        x = x*2%p
      }
    })
    ctx.fillStyle = '#e8eefc'
    ctx.fillRect(0,0,120,120)
    ctx.fillStyle = '#254fce'
    cells.forEach((hit,i)=>{ if(hit) ctx.fillRect(i%120,Math.floor(i/120),1,1) })
    buttons.forEach((button,i)=>button.setAttribute('aria-pressed',String(i===selected)))
    grid.querySelector('output').textContent = cells.reduce((n,x)=>n+x,0).toLocaleString('en-US')+' / 14,400'
  }
  buttons.forEach((button,i)=>button.addEventListener('click',()=>draw(i)))
  draw(1)
}
const toy = document.querySelector('#toy')
if(toy){
  const selects = [...toy.querySelectorAll('select')]
  const cells = toy.querySelector('.cells')
  function count(){
    cells.replaceChildren()
    const missed = []
    for(let i=0;i<12;i++){
      const box = document.createElement('span')
      box.textContent = i
      if(selects.some(s=>i%s.length===Number(s.value))) box.className='hit'
      else missed.push(i)
      cells.append(box)
    }
    toy.querySelector('output').textContent = 'Escaping integers in this period include '+missed.join(', ')+'.'
  }
  toy.addEventListener('change',count)
  count()
}
