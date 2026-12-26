"use strict"
const assert=require("node:assert/strict")
const I=BigInt
function choose(n,k) {
  let v=1n
  for(let j=1;j<=k;j++) v=v*I(n-j+1)/I(j)
  return v
}
function score(rel,mass,r,b) {
  let value=0n
  for(let i=0;i<mass.length;i++) {
    let below=0n,tied=0n
    for(let j=0;j<mass.length;j++) {
      if(rel[j][i]) below+=mass[j]
      else if(!rel[i][j]) tied+=mass[j]
    }
    for(let j=0;j<=r;j++) value+=mass[i]*b[j]*tied**I(j)*below**I(r-j)
  }
  return value
}
function onChain(rel,p,r,b) {
  const weights=p.slice()
  function reduce(ids) {
    if(!ids.length)return
    const top=ids.filter(i=>!ids.some(j=>rel[i][j]))
    if(top.length===1) {reduce(ids.filter(i=>i!==top[0]));return}
    const sum=top.reduce((s,i)=>s+weights[i],0n)
    const base=score(rel,weights,r,b)
    for(let i of top)weights[i]=0n
    let best=-1n,keep=-1
    for(let i of top) {
      weights[i]=sum
      const val=score(rel,weights,r,b)
      if(val>best){best=val;keep=i}
      weights[i]=0n
    }
    assert(best>=base)
    weights[keep]=sum
    reduce(ids.filter(i=>weights[i]>0n))
  }
  reduce(weights.map((_,i)=>i))
  for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
    if(weights[i] && weights[j])assert(rel[i][j]||rel[j][i])
  }
  assert(score(rel,weights,r,b)>=score(rel,p,r,b))
}
let posets=0,compressions=0
for(let m=1;m<=5;m++){
  const pairs=[]
  for(let j=1;j<m;j++)for(let i=0;i<j;i++)pairs.push([i,j])
  for(let mask=0;mask<2**pairs.length;mask++){
    const rel=Array.from({length:m},()=>Array(m).fill(false))
    pairs.forEach(([i,j],k)=>{rel[i][j]=!!(mask&(1<<k))})
    let ok=true
    for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)for(let k=j+1;k<m;k++)
      if(rel[i][j]&&rel[j][k]&&!rel[i][k])ok=false
    if(!ok)continue
    posets++
    for(let r=2;r<=5;r++)for(let test=0;test<3;test++){
      const p=Array.from({length:m},(_,j)=>I(1+(j*3+test*j+mask)%5))
      const b=Array.from({length:r+1},(_,j)=>test===0?(j===0?1n:j===1?I(r):0n):
        test===1?choose(r,j):I((1+7*j+r)%4))
      onChain(rel,p,r,b)
      compressions++
    }
  }
}

function wins(sites,masses,weights,numerator,denominator,sqrtTwo=false){
  let value=0n
  for(let i=0;i<sites.length;i++){
    function opponents(j,amount,weight) {
      if(j===weights.length){
        const good=sqrtTwo ? amount*amount<2n*sites[i]*sites[i] :
          denominator*amount<numerator*sites[i]
        if(good)value+=masses[i]*weight
        return
      }
      for(let k=0;k<sites.length;k++)
        opponents(j+1,amount+weights[j]*sites[k],weight*masses[k])
    }
    opponents(0,0n,1n)
  }
  return value
}
let weightedLaws=0,jumpChecks=0
for(let r=2;r<=5;r++)for(let h=1;h<=r;h++){
  const weights=Array.from({length:r},(_,j)=>j<h?1n:3n)
  const subset=[1n,I(h),...Array(r-1).fill(0n)]
  for(const sites of [[1n,2n,5n],[8n,9n,10n,13n],[2n,3n,4n,5n,9n],
                       [1n,128n,16384n],[1n,512n,262144n]]){
    const p=sites.map((_,j)=>I(2+j%3))
    for(const [top,den,atRoot] of [[7n,5n,false],[0n,1n,true]]){
      const rel=sites.map(x=>sites.map(y=>atRoot?2n*x*x<=y*y:top*x<=den*y))
      const w=wins(sites,p,weights,top,den,atRoot)
      const bound=score(rel,p,r,subset)
      assert(w<=bound)
      if(sites[1]>=128n)assert.equal(w,bound)
      weightedLaws++
    }
  }
}
for(let r=2;r<=5;r++){
  const weights=Array(r).fill(1n),s=[5n,7n,640n,896n],p=[4n,2n,8n,4n]
  const w=wins(s,p,weights,3n,2n)
  const levels=[5n,640n],masses=[6n,12n]
  const base=wins(levels,masses,weights,3n,2n)
  const gain=choose(r,2)*4n*8n**2n*6n**I(r-2)
  assert(w>=base+gain)
  jumpChecks++
}
console.log(JSON.stringify({posets,compressions,weightedLaws,jumpChecks}))
