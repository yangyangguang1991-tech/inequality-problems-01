"use strict"
const assert=require("node:assert/strict")
const six=[0,1,2,3,4,5], idx=k=>Array.from({length:k},(_,i)=>i)
const comb=(a,k)=>k===0?[[]]:a.flatMap((v,i)=>comb(a.slice(i+1),k-1).map(t=>[v,...t]))
const perms=a=>a.length?a.flatMap((v,i)=>perms(a.filter((_,j)=>i!==j)).map(t=>[v,...t])):[[]]
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a)
function prim(a){const v=a.find(x=>x!==0);return v===undefined?a:a.map(x=>x/((v<0?-1:1)*a.reduce(gcd,0)))}
function det(a){return a.length?a[0].reduce((s,v,j)=>s+(j%2?-1:1)*v*det(a.slice(1).map(r=>r.filter((_,i)=>i!==j))),0):1}
const pool=[...six.map(i=>six.map(j=>Number(i===j))),...six.map(i=>six.map(j=>1-3*Number(i===j)))]
const rows=[],keys=new Map(),ids=new Map()
for(const c of comb(idx(12),5)){
 const v=c.map(i=>pool[i]), w=prim(six.map(j=>(j%2?-1:1)*det(v.map(row=>row.filter((_,i)=>i!==j)))))
 const key=w.join(",")
 if(!keys.has(key)){keys.set(key,rows.length);rows.push(w)}
 ids.set(c.join(","),keys.get(key))
}
const zero=keys.get("0,0,0,0,0,0"), candidates=[], ck=new Set()
const orders=perms(idx(5))
for(const a of comb(six,5))for(const b of comb(six,5))for(const p of orders){
 const raw=idx(32).map(m=>ids.get(idx(5).map(i=>m&(1<<i)?b[p[i]]+6:a[i]).sort((x,y)=>x-y).join(",")))
 if(raw.includes(zero))continue
 const c=[...new Set(raw)].sort((x,y)=>x-y), key=c.join(",")
 if(!ck.has(key)){ck.add(key);candidates.push(c)}
}
function difference(x,a,y,b){
  assert([x,a,y,b].every(z=>Number.isInteger(z)&&Math.abs(z)<1000000))
  return x*a-y*b
}
function reduce(v,B){
 let r=[...v]
 for(let k=0;k<6;k++)if(B[k]&&r[k]){
    const x=B[k][k],y=r[k]
    r=prim(r.map((e,j)=>difference(x,e,y,B[k][j])))
    assert(r.every(Number.isSafeInteger))
 }
 return r
}
const iszero=r=>r.every(x=>!x)
function insert(B,v){
 const u=reduce(v,B),k=u.findIndex(x=>x)
 if(k<0)return B
 const C=B.map(r=>r&&r[k]?prim(r.map((x,j)=>difference(x,u[k],r[k],u[j]))):r)
 C[k]=u
 return C
}
const visited=new Set(),solutions=new Map()
function visit(B){
 const key=B.map(r=>r?r.join(","):"").join("/")
 if(visited.has(key))return
 visited.add(key)
 const rank=B.filter(Boolean).length
 if(rank===6)return
 const residual=rows.map(r=>reduce(r,B))
 const codes=residual.map(v=>iszero(v)?"":v.join(","))
 const forced=[],known=new Set()
 let options=null
 for(const c of candidates){
   if(c.some(i=>codes[i]===""))continue
   const uniq=[...new Set(c.map(i=>codes[i]))]
   if(uniq.length===1){const v=uniq[0];if(!known.has(v)){forced.push(residual[c[0]]);known.add(v)}}
   if(options===null||uniq.length<options.length)options=uniq.map(code=>residual[c.find(i=>codes[i]===code)])
 }
 if(!options){solutions.set(key,B);return}
 if(forced.length){let C=B;for(const r of forced)C=insert(C,r);visit(C);return}
 for(const r of options)visit(insert(B,r))
}
visit(Array(6).fill(null))
const sol=[...solutions.values()]
const ranks=sol.reduce((m,s)=>{const r=s.filter(Boolean).length;m[r]=(m[r]||0)+1;return m},{})
const lines=sol.filter(b=>b.filter(Boolean).length===5).map(B=>{
 const k=B.findIndex(r=>r===null), mult=B.reduce((a,r,i)=>{const m=a*(r?r[i]:1);assert(Number.isSafeInteger(m));return m},1)
 const v=B.map((r,i)=>r?-(mult/r[i])*r[k]:mult);assert(v.every(Number.isSafeInteger));return prim(v)
})
assert.deepEqual(ranks,{"5":12})
assert.deepEqual(lines.map(x=>x.join(",")).sort(),pool.map(prim).map(x=>x.join(",")).sort())
console.log(JSON.stringify({forms:rows.length-1,choices:candidates.length,states:visited.size,exceptionalLines:lines.length}))
