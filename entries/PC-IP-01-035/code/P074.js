'use strict'
const assert=require('node:assert/strict'),fs=require('node:fs')
const witnesses=JSON.parse(fs.readFileSync(process.argv[2]||'minor-witnesses.json','utf8'))
const range=n=>Array.from({length:n},(_,i)=>i)
const perms=a=>a.length?a.flatMap(x=>perms(a.filter(y=>x!==y)).map(q=>[x,...q])):[[]]
const alter=(t,i,d)=>t.map((s,j)=>s+(i===j?d:0))
const triples=(k,dims)=>{
 const ans=[]
 for(const x of range(3))for(const y of range(6)){
  const z=k-x-y
  if(z>=0&&z<=dims[2])ans.push([x,y,z])
 }
 return ans
}
function permutations(n,B){
 const G=[]
 if(n===10){
  for(const p of perms([1,2,3]))for(const b of [0,12])for(const x of range(4))
   G.push(B.map(y=>B.indexOf(((y&12)^(y>=4?b:0))|((y<4?x:0)^[0,...p][y&3]))))
 }else if(n===16){
  for(const j of range(4)){
   G.push(B.map(y=>y^(1<<j)))
   for(const k of range(4))if(j!==k)G.push(B.map(y=>y^((y&(1<<j))?(1<<k):0)))
  }
 }else{
  for(const p of perms([0,1,2]))for(const t of [4,5,6,7])for(const h of range(8)){
   G.push(B.map(y=>y>=8?8+p[y-8]:h^((y&1)?p[0]^p[1]:0)^((y&2)?p[0]^p[2]:0)^((y&4)?t:0)))
  }
 }
 for(const g of G)assert.deepEqual(g.slice().sort((a,b)=>a-b),range(n))
 return G
}
function check(n,[L,entries]){
 const k=BigInt(L),B=n===10?[0,1,2,3,5,6,7,9,10,11]:range(n),G=permutations(n,B)
 const dims=[2,5,n-7],all=(1<<n)-1,D=range(n),C=range(3)
 const sub=a=>D.filter(i=>a&(1<<i))
 const plane=a=>sub(a).length===4&&sub(a).reduce((x,j)=>x^B[j],0)===0
 const canonical=Array(1<<n),rep=[],size=[]
 for(let a=0;a<=all;a++)if(canonical[a]===undefined){
  const stack=[a];canonical[a]=a;rep.push(a);size[a]=1
  while(stack.length){
   const b=stack.pop(),J=sub(b)
   for(const g of G){
    let y=0
    for(const j of J)y|=1<<g[j]
    assert.equal(plane(b),plane(y))
    if(canonical[y]===undefined){canonical[y]=a;stack.push(y);size[a]++}
   }
  }
 }
 const id=new Map(),obj=[],list=x=>triples(x,dims)
 const col=(a,z)=>id.get([canonical[a],...z].join())
 for(const a of rep)for(const z of list(sub(a).length)){
  id.set([a,...z].join(),obj.length)
  obj.push(0n)
 }
 for(const a of rep)if(plane(a)&&(n!==11||a>=256))obj[col(a,[2,2,0])]=BigInt(size[a])
 if(n===11)for(const j of range(4))obj[col(all^255,[0,j,3-j])]=BigInt(Math.floor((5-j)/2))
 const rows=[]
 const put=(terms,rhs=0)=>{assert(terms.every(([j])=>Number.isInteger(j)));rows.push([terms,BigInt(rhs)])}
 for(const a of rep){
  const J=sub(a),m=J.length
  put(list(m).map(z=>[col(a,z),1]),1)
  if(m>0)for(const t of list(m-1)){
   put([...C.filter(j=>t[j]<dims[j]).map(j=>[col(a,alter(t,j,1)),t[j]+1]),...J.map(i=>[col(a^(1<<i),t),-1])])
  }
  if(m<n)for(const z of list(m+1)){
   put([...C.filter(j=>z[j]>0).map(j=>[col(a,alter(z,j,-1)),dims[j]-z[j]+1]),...sub(all^a).map(i=>[col(a^(1<<i),z),-1])])
  }
  if(a<canonical[all^a])for(const z of list(m)){
   put([[col(a,z),1],[col(all^a,C.map(i=>dims[i]-z[i])),-1]])
  }
 }
 assert(k>0n)
 const base={n,orbits:rep.length,columns:id.size,rows:rows.length,den:L,terms:entries.length}
 if(n===11){
  const x=Array(id.size).fill(0n)
  for(const [j,v] of entries){assert(j>=0&&j<id.size&&BigInt(v)>=0n);x[j]+=BigInt(v)}
  for(const [terms,rhs] of rows)assert.equal(terms.reduce((s,[j,w])=>s+BigInt(w)*x[j],0n),k*rhs)
  const gain=x.reduce((s,v,j)=>s+v*obj[j],0n)-2n*k
  assert.equal(gain,355392n)
  return {...base,excessNumerator:String(gain)}
 }
 const z=obj.map(t=>-k*t)
 let rhs=0n
 for(const [i,v] of entries){
  const [terms,b]=rows[i];rhs+=b*BigInt(v)
  for(const [j,w] of terms)z[j]+=BigInt(w)*BigInt(v)
 }
 assert.equal(rhs,2n*k);assert(z.every(t=>t>=0n))
 return {...base,positiveResiduals:z.filter(t=>t>0n).length}
}
console.log(JSON.stringify([10,16,11].map((n,i)=>check(n,witnesses[i]))))
