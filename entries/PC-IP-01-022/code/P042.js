"use strict"
const assert = require("node:assert/strict")
const range=n=>Array.from({length:n},(_,i)=>i)
const comb=(a,k)=>k===0?[[]]:a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(c=>[x,...c]))
function perm(a){return !a.length?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(p=>[x,...p]))}
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0),gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a)
function primitive(a){const d=a.reduce(gcd,0);if(!d)return a;const s=a.find(x=>x!==0)>0?d:-d;return a.map(x=>x/s)}
function det(a){if(a.length===0)return 1;return a[0].reduce((s,x,j)=>s+(j%2?-1:1)*x*det(a.slice(1).map(r=>r.filter((_,i)=>i!==j))),0)}
const six=range(6), cn2=comb(six,2), picks=comb(six,4), orders=perm(range(4))
const pool=[...six.map(i=>six.map(j=>Number(i===j))),...six.map(i=>six.map(j=>1-3*Number(i===j)))]
const rows=[], ids=new Map(),L=new Map()
for(const c of comb(range(12),4)){
  const v=c.map(i=>pool[i])
  const u=primitive(cn2.map(([a,b])=>((a+b-1)%2?-1:1)*det(v.map(r=>r.filter((_,i)=>i!==a&&i!==b)))))
  const key=u.join(",")
  if(!ids.has(key)){ids.set(key,rows.length); rows.push(u)}
  L.set(c.join(","),ids.get(key))
}
const zero=ids.get(Array(15).fill(0).join(","))
const candidates=[],candKeys=new Set()
for(const a of picks)for(const b of picks)for(const p of orders){
  const raw=range(16).map(m=>L.get(range(4).map(j=>m&(1<<j)?b[p[j]]+6:a[j]).sort((x,y)=>x-y).join(",")))
  if(raw.includes(zero))continue
  const list=[...new Set(raw)].sort((x,y)=>x-y), key=list.join(",")
  if(candKeys.has(key))continue
  candKeys.add(key);candidates.push(list)
}

const parity=new Uint8Array(1<<15)
for(let i=1;i<parity.length;i++)parity[i]=parity[i>>1]^(i&1)
const bitRows=rows.map(r=>r.reduce((m,v,j)=>m|((v&1)<<j),0))
const modTwoChoices=candidates.map(c=>[...new Set(c.map(j=>bitRows[j]))])
const bad=[]
for(let p=1;p<parity.length;p++)
  if(!modTwoChoices.some(c=>c.every(f=>parity[p&f])))bad.push(p)
const pp=perm(six).map(p=>cn2.map(([a,b])=>cn2.findIndex(([c,d])=>
 (p[a]===c&&p[b]===d)||(p[b]===c&&p[a]===d))))
const seen=new Set(),representatives=[]
for(const v of bad)if(!seen.has(v)){
  representatives.push(v)
  for(const m of pp)seen.add(m.reduce((x,j,i)=>x|(((v>>j)&1)<<i),0))
}
assert.equal(seen.size,bad.length)
const par=parity
const P=101, inv=Array.from({length:P},(_,i)=>{for(let j=1;j<P;j++)if((i*j)%P===1)return j;return 0})
function reduced(v,basis){
  const z=v.map(x=>(x%P+P)%P)
  for(let k=0;k<15;k++){
    if(!basis[k]||!z[k])continue
    const factor=z[k]
    for(let j=k;j<15;j++)z[j]=(z[j]+P*P-factor*basis[k][j])%P
  }
  const k=z.findIndex(x=>x)
  return k<0?null:z.map(x=>x*inv[z[k]]%P)
}
function insert(basis,v){
 const b=basis.slice(), r=reduced(v,b), k=r.findIndex(x=>x)
 b[k]=r
 return b
}
let nodes=0, unresolved=[]
function search(basis,lists,depth){
  nodes++
  if(basis.filter(Boolean).length===15)return true
  const unique=new Map(), vectors=rows.map(row=>reduced(row,basis))
  const codes=vectors.map(v=>v?v.join(","):"")
  let chosen, short=999
  const needed=[]
  for(const list of lists){
    if(list.some(i=>!vectors[i]))continue
    const distinct=new Map(list.map(i=>[codes[i],i]))
    const c=[...distinct.values()]
    needed.push(c)
    if(c.length===1)unique.set(codes[c[0]],c[0])
    if(c.length<short){short=c.length;chosen=c}
  }
  if(!needed.length)return false
  if(unique.size){
    let b=basis
    for(const i of unique.values())if(reduced(rows[i],b))b=insert(b,rows[i])
    return search(b,needed,depth+1)
  }
  return chosen.every(i=>search(insert(basis,rows[i]),needed,depth+1))
}
for(const b of representatives){
 const lists=candidates.map(c=>c.filter(i=>!par[bitRows[i]&b]))
 if(!search(Array(15).fill(null),lists,0))unresolved.push(b)
}
assert.equal(rows.length,261)
assert.equal(candidates.length,3645)
assert.equal(bad.length,1242)
assert.equal(representatives.length,18)
assert.deepEqual(unresolved,[])
console.log(JSON.stringify({forms:rows.length-1,pairings:candidates.length,mod2:bad.length,orbits:representatives.length,nodes,unresolved:unresolved.length}))
