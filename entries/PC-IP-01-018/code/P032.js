"use strict"
const assert=require("node:assert/strict")
const Z=BigInt
function gcd(a,b){a=a<0n?-a:a;while(b){const t=a%b;a=b;b=t}return a}
function rat(a,b=1n){a=Z(a);b=Z(b);assert(b>0n);const d=gcd(a,b);return [a/d,b/d]}
function plus(a,b){return rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
function minus(a,b){return rat(a[0]*b[1]-b[0]*a[1],a[1]*b[1])}
function product(a,b){return rat(a[0]*b[0],a[1]*b[1])}
function quotient(a,b){return rat(a[0]*b[1],a[1]*b[0])}
function cmp(a,b){const d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0}
const one=rat(1),zero=rat(0),key=x=>x[0]+"/"+x[1]
function tuples(m,n,visit){
  const a=[]
  function fill(begin){
    if(a.length===n){visit(a);return}
    for(let i=begin;i<m;i++){a.push(i);fill(i);a.pop()}
  }
  fill(0)
}
function allTrees(r,c,R){
  const set=new Map([[key(one),one]])
  for(;;){
    const items=[...set.values()]
    tuples(items.length,r,which=>{
      const output=quotient(which.reduce((sum,i)=>plus(sum,items[i]),zero),c)
      if(cmp(output,R)<0)set.set(key(output),output)
    })
    if(set.size===items.length)return [...set.values()].sort(cmp)
    assert(set.size<90)
  }
}
function permCount(tuple){
  let count=1n,multiplicity=0,last=-1
  for(let j=0;j<tuple.length;j++){
    multiplicity=tuple[j]===last?multiplicity+1:1
    count=count*Z(j+1)/Z(multiplicity)
    last=tuple[j]
  }
  return count
}
let treesChecked=0,inequalities=0,chainLaws=0,ordinaryJumps=0,branchJumps=0
const grids=[
  [2,[[7,5],[3,2],[152,100],[153,100],[157,100],[1587,1000],[1588,1000],
      [159,100],[1601,1000],[161,100],[1615,1000],[16179,10000]]],
  [3,[[17,10],[7,4],[19,10],[197,100],[199,100],[1999,1000]]],
  [4,[[2,1],[21,10],[22,10],[23,10]]],
  [5,[[22,10],[23,10],[25,10],[256,100]]],
  [6,[[24,10],[25,10],[27,10],[279,100]]]]
for(const [r,entries] of grids)for(const [u,v] of entries){
  const c=rat(u,v),E=allTrees(r,c,c),step=y=>quotient(plus(y,rat(r-1)),c)
  const A=[],H=[]
  for(let a=step(one);cmp(a,c)<0;a=step(a)) A.push(a)
  if(r===2)for(let h=quotient(rat(4),product(c,c));cmp(h,c)<0;h=step(h)) H.push(h)
  assert.equal(E.map(key).join(" "),[one,...A,...H].sort(cmp).map(key).join(" "))
  const m=A.length,b=H.length,cut=r===2?quotient(rat(4),product(c,c)):null
  const chain=b>0 && b===m-2?[one,A[0],A[1],...H]:[one,...A]
  assert(chain.length===m+1)
  if(r===2 && b)assert.equal(chain.filter(t=>cmp(t,cut)>=0).length,b)
  const eta=quotient(minus(c,E.at(-1)),product(rat(2),c))
  const pert=E.map(x=>plus(x,product(eta,minus(x,one))))
  assert(cmp(pert.at(-1),c)<0)
  tuples(E.length,r,t=>{
    const s=t.reduce((sum,i)=>plus(sum,E[i]),zero)
    const h=t.reduce((sum,i)=>plus(sum,pert[i]),zero)
    const nz=t.filter(j=>j>0)
    E.forEach((y,j)=>{
      const weak=cmp(s,product(c,y))<=0
      if(weak)assert(cmp(h,product(c,pert[j]))<0)
      const pred=nz.length===0?j>0:nz.length===1?cmp(step(E[nz[0]]),y)<=0:
        r===2 && nz.every(i=>i===1) && cmp(y,cut)>=0
      assert.equal(weak,pred);inequalities++
    })
  })
  for(let h=0;h<6;h++){
    const mass=chain.map((_,i)=>Z(1+(3*i+h*i+u)%7))
    const low=mass[0],upper=mass.slice(1).reduce((a,b)=>a+b,0n)
    let direct=0n
    tuples(chain.length,r,t=>{
      const w=permCount(t)*t.reduce((pv,i)=>pv*mass[i],1n)
      const s=t.reduce((sum,i)=>plus(sum,chain[i]),zero)
      chain.forEach((y,j)=>{if(cmp(s,product(c,y))<=0)direct+=mass[j]*w})
    })
    const squares=mass.slice(1).reduce((a,b)=>a+b*b,0n)
    let expected=low**Z(r)*upper+Z(r)*low**Z(r-1)*(upper*upper-squares)/2n
    if(r===2 && b)expected+=mass[1]**2n*mass.reduce((n,x,j)=>cmp(chain[j],cut)>=0?n+x:n,0n)
    assert.equal(direct,expected);chainLaws++
  }
  treesChecked++
}
// Locate each of the first 18 A and 15 H thresholds in disjoint exact dyadic cells.
const scale=1n<<44n
function bracket(root){
  let lo=scale,hi=2n*scale
  while(hi-lo>1n){const mid=(lo+hi)/2n,c=rat(mid,scale)
    if(cmp(root(c),c)<0)hi=mid;else lo=mid}
  return [lo,hi]
}
const A=[],B=[]
for(let j=1;j<=18;j++)A.push(bracket(c=>{
  let a=one;for(let k=0;k<j;k++)a=quotient(plus(one,a),c);return a
}))
for(let j=0;j<15;j++)B.push(bracket(c=>{
  let a=quotient(rat(4),product(c,c));for(let k=0;k<j;k++)a=quotient(plus(one,a),c)
  return a
}))
for(let j=1;j<A.length;j++){assert(A[j-1][1]<A[j][0]);ordinaryJumps++}
for(let j=0;j<B.length;j++){assert(A[j+2][1]<B[j][0] && B[j][1]<A[j+3][0]);branchJumps++}
// Classify critical comparisons over Q(C), where C*C=C+r-1.
let criticalCases=0
for(let r=2;r<=6;r++){
  const rr=rat(r-1),discriminant=rat(4*r-3)
  const unit=[one,zero],C=[zero,one]
  const add2=(x,y)=>[plus(x[0],y[0]),plus(x[1],y[1])]
  const scale2=(x,t)=>x.map(v=>product(v,t))
  const atC=([a,b])=>[product(rr,b),plus(a,b)]
  const overC=([a,b])=>[minus(b,quotient(a,rr)),quotient(a,rr)]
  function sign([a,b]){
    const part=plus(product(rat(2),a),b),i=cmp(part,zero),j=cmp(b,zero)
    if(i===0)return j
    if(j===0 || i===j)return i
    const squares=cmp(product(part,part),product(discriminant,product(b,b)))
    return i*squares
  }
  const levels=[unit],sites=[],label=[]
  for(let j=0;j<6;j++){
    const next=overC(add2(levels[j],[rr,zero]))
    levels.push(next)
    sites.push(levels[j],scale2(add2(levels[j],next),rat(1,2)))
    label.push(j,j)
  }
  sites.push(C);label.push(99)
  function check(t){
    const amount=t.reduce((sum,i)=>add2(sum,sites[i]),[zero,zero])
    const upper=t.map(i=>label[i]).filter(j=>j!==0)
    for(let i=0;i<sites.length;i++){
      const margin=add2(atC(sites[i]),scale2(amount,rat(-1)))
      if(sign(margin)>0){
        assert(label[i]>0)
        if(upper.length===1)assert(upper[0]<label[i])
        if(upper.length>=2)assert(r===2 && upper.every(j=>j===1) && label[i]>=4)
      }
      criticalCases++
    }
  }
  if(r<=3)tuples(sites.length,r,check)
  else for(let j=0;j<250;j++)check(Array.from({length:r},(_,i)=>(j*j+3*i*j+7*i+Math.floor(j/11))%sites.length))
}
console.log(JSON.stringify({treesChecked,inequalities,chainLaws,ordinaryJumps,branchJumps,criticalCases}))
