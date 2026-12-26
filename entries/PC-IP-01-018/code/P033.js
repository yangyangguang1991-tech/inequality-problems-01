"use strict"
const assert=require("node:assert/strict")
const Z=BigInt
function gcd(a,b){a=a<0n?-a:a;while(b){const t=a%b;a=b;b=t}return a}
function rat(a,b=1n){
  a=Z(a);b=Z(b);assert(b>0n)
  const g=gcd(a,b);return [a/g,b/g]
}
function add(a,b){return rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function sub(a,b){return rat(a[0]*b[1]-b[0]*a[1],a[1]*b[1])}
function mul(a,b){return rat(a[0]*b[0],a[1]*b[1])}
function div(a,b){return rat(a[0]*b[1],a[1]*b[0])}
const one=rat(1),zero=rat(0),den=2n**60n
function rightOfRoot(p,r,m){
  let s=0n
  for(let j=1;j<m;j++)s+=den**Z(j)*p**Z(m-1-j)
  return Z(r-1)*s<p**Z(m-1)
}
function bracket(r,m){
  let left=den,right=Z(r)*den
  assert(!rightOfRoot(left,r,m));assert(rightOfRoot(right,r,m))
  while(right-left>1n){
    const mid=(left+right)/2n
    if(rightOfRoot(mid,r,m))right=mid
    else left=mid
  }
  return [left,right]
}
function ladder(p,m,miss){
  const c=rat(p,den),inverse=[one],powers=[one]
  for(let j=1;j<m;j++){
    inverse.push(div(inverse.at(-1),c));powers.push(mul(powers.at(-1),c))
  }
  const span=sub(one,inverse[m-1])
  const x=inverse.map(v=>div(sub(one,v),span))
  if(miss>=0){
    const g=Array(m-1).fill(one)
    const other=powers.slice(0,m-1).reduce((s,v,j)=>j===miss?s:add(s,v),zero)
    g[miss]=div(sub(zero,other),powers[miss])
    const eta=rat(1,2n**36n)
    let d=zero
    for(let j=0;j<m-1;j++){
      d=div(add(d,g[j]),c)
      x[j+1]=add(x[j+1],mul(eta,d))
    }
    assert.equal(d[0],0n)
  }
  const common=x.reduce((l,v)=>l/gcd(l,v[1])*v[1],1n)
  const site=x.map(v=>v[0]*(common/v[1]))
  assert.equal(site[0],0n);assert.equal(site[m-1],common)
  for(let j=1;j<m;j++)assert(site[j]>site[j-1])
  return site
}
let roots=0,ladders=0,comparisons=0,patternsMissed=0
for(let r=2;r<=5;r++)for(let m=2;m<=8;m++){
  if((r-1)*(m-1)<=1)continue
  const [below,above]=bracket(r,m)
  for(let miss=-1;miss<m-1;miss++){
    const p=miss<0?above:below,site=ladder(p,m,miss)
    const mass=site.map((_,j)=>Z(1+(r+3*j+m*j)%7))
    const picks=[]
    let lost=0n,typeCount=0
    function visit(begin,nWays,productWeight,sum){
      if(picks.length<r){
        for(let j=begin;j<m;j++){
          let multiplicity=1
          for(let k=picks.length-1;k>=0 && picks[k]===j;k--)multiplicity++
          const ways=nWays*Z(picks.length+1)/Z(multiplicity)
          picks.push(j)
          visit(j,ways,productWeight*mass[j],sum+site[j])
          picks.pop()
        }
        return
      }
      for(let k=0;k<m;k++){
        const nonminimum=picks[0]<k
        const exceptional=miss>=0 && k===miss+1 && picks[0]===miss &&
                           picks.slice(1).every(j=>j===m-1)
        const win=p*site[k]>den*sum
        assert.equal(win,nonminimum && !exceptional)
        if(nonminimum && !win){lost+=mass[k]*nWays*productWeight;typeCount++}
        comparisons++
      }
    }
    visit(0,1n,1n,0n)
    const penalty=miss<0?0n:Z(r)*mass[miss]*mass[miss+1]*mass[m-1]**Z(r-1)
    assert.equal(lost,penalty)
    assert.equal(typeCount,miss<0?0:1)
    patternsMissed+=typeCount;ladders++
  }
  roots++
}
console.log(JSON.stringify({roots,ladders,comparisons,patternsMissed}))
