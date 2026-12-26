"use strict"
// AG2. Fano incidence and the two-sided cuts. Node.js 18+, no packages.
const check=require("node:assert/strict")
const pts=[0,1,2,3,4,5,6,7], pop=m=>m?pop(m&(m-1))+1:0
const sub=m=>pts.filter(j=>m>>j&1), xor=m=>sub(m).reduce((a,b)=>a^b,0)
const all=Array.from({length:256},(_,j)=>j)
const mask=y=>y.reduce((m,b,i)=>m+(b?1<<i:0),0)
let fano={},cuts={}
for(const k of [3,5,6,7]){
 const M=k===3?14:256-(1<<(8-k)),H=k===3?0:254-M,dim=k===3?2:3
 if(k>3){
  let n=0
  for(let S=M;;S=(S-1)&M){
   let j=pop(S),lines=0,penalty=0
   for(let t of all)if((S&t)===t&&pop(t)===3){
    let p=xor(t)
    if(!p)lines++
    else penalty+=M>>p&1?3:4
   }
   let mult=k===7?2:3
   let R=(j?2*(j-1)*(j-2):0)-penalty
   check(R>=lines*(4-mult*(j-3)))
   if(!lines&&(j!==3||!sub(M&~S).includes(xor(S))))check(R===0)
   if(S===M)fano[k]={penalty,lines}
   n++
   if(!S)break
  }
  check.equal(n,1<<k)
 }
 let pairs=[new Set(),new Set(),new Set()]
 function record(p,q){
  if((p&1)>(q&1))return
  pairs[(p&1)+(q&1)].add((p&M)|((q&M)<<8))
 }
 if(k===3){
  for(let a of pts)for(let b of pts)for(let c of pts)for(let d=0;d<16;d++){
   let x=[a^b^c,a,b,c];record(mask(x),mask(x.map(i=>i^d)))
  }
 }else{
  let sets=new Map()
  for(let a of pts)for(let b of pts)for(let c of pts)for(let d=0;d<=8;d++){
   let y=pts.map(i=>d^(i&1?a:0)^(i&2?b:0)^(i&4?c:0))
   let sig=sub(H).map(i=>+(y[i]!==0)).join("")+(k===5?+(y[1]===y[2]):"")
   let p=mask(y)&(1|M)
   if(!sets.has(p))sets.set(p,new Set())
   sets.get(p).add(sig)
  }
  for(let [p,u] of sets)for(let [q,v] of sets)if([...u].some(i=>v.has(i)))record(p,q)
 }
 const bases=all.filter(i=>(i&M)===i&&pop(i)===dim&&xor(i)!==0)
 function score(bits){
  let a=bits&255,b=bits>>8,z=0
  for(let I of bases)for(let J of bases)
   z=Math.max(z,pop((I^J)&(a|b))+pop(I&J&a)+pop(I&J&b))
  return z
 }
 let rows=pairs.map(v=>{
  let p=Array(2*dim+1).fill(0)
  function rec(u){
   let low=u.reduce((a,b)=>a&b),high=u.reduce((a,b)=>a|b)
   let n=score(low)
   if(low===high||(k>3&&n===2*dim)){p[n]++;return}
   let bit=(high^low)&-(high^low)
   rec(u.filter(x=>!(x&bit)));rec(u.filter(x=>x&bit))
  }
  rec([...v]);return p
 })
 cuts[k]=rows
}
check.deepEqual(cuts,{
 3:[[1,0,0,0,4],[0,0,0,4,7],[0,0,3,0,22]],
 5:[[1,0,0,0,6,0,23],[0,0,0,4,2,12,47],[0,0,1,0,14,0,125]],
 6:[[1,0,0,0,6,0,44],[0,0,0,4,0,18,81],[0,0,0,0,13,0,205]],
 7:[[1,0,0,0,14,0,42],[0,0,0,7,0,21,77],[0,0,0,0,7,0,174]]})
check.deepEqual(fano,{5:{penalty:28,lines:2},6:{penalty:52,lines:4},7:{penalty:84,lines:7}})
console.log(JSON.stringify({fano,cuts}))
