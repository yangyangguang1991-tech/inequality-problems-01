"use strict"
// AF2. Rearranged three-term sums and auxiliary support counts.
const assert=require("node:assert/strict")
const N=32,M=8*N,L=90000
let rows=[]
for(let i=0;i<6;i++){
 let p=i===5?16:32-i
 let cap=i>=4?L/2:(200+3*(i+1))**2
 let mass=8*N*L/3,values=[]
 for(let j=0;j<M;j++){
  let v=Math.min(mass,j<p?L:j<3*N?L/2:cap)
  values.push(BigInt(v))
  mass-=v
 }
 assert.equal(mass,0)
 let q=0n
 for(let j=0;j<M;j++)for(let k=0;k<M;k++)
  q+=values[j]*values[k]*values[j^k]
 let den=BigInt(L)**3n*BigInt(8*N)**2n
 let num=q*9n
 assert(9n*num<5n*den)
 rows.push([p,cap,Number(10n**9n*num/den)])
}
const xs=Array.from({length:8},(_,i)=>i)
const pop=n=>n?n%2+pop(n>>1):0
function rank(mask){
 let s=new Set([0])
 for(let i of xs)if(mask>>i&1)for(let j of [...s])s.add(j^(i+8))
 return Math.log2(s.size)
}
let counts={},unions={},patterns=[new Set(),new Set()]
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++)for(let v=0;v<8;v++){
 let m=0
 for(let i of xs)if(v^(i&1?a:0)^(i&2?b:0)^(i&4?c:0))m|=1<<i
 patterns[m&1].add(m&254)
}
for(let z=0;z<2;z++)for(let m of patterns[z]){
 let k=[z,pop(m),rank(m)].join("/")
 counts[k]=(counts[k]||0)+1
}
for(let a of patterns[0])for(let b of patterns[0]){
 let j=pop(a|b)
 unions[j]=(unions[j]||0)+1
}
let cubes={}
for(let m=0;m<256;m++){
 let size=pop(m),dim=rank(m)
 for(let i=0;i<8;i++)if((m>>i&1)===0){
  let n=m|(1<<i)
  assert(rank(n)>=dim)
 }
 if(dim===4&&size===4)assert(rank(255-m)===4)
 if(m&1)continue
 let key=size+"/"+dim
 cubes[key]=(cubes[key]||0)+1
}
assert.deepEqual(unions,{0:1,4:21,6:105,7:129})
assert.deepEqual(counts,{"0/0/0":1,"0/4/3":7,"0/6/4":7,"0/7/4":1,
 "1/3/3":7,"1/5/4":21,"1/6/4":7,"1/7/4":1})
assert.equal(cubes["4/3"],7)
assert.equal(cubes["4/4"],28)
console.log(JSON.stringify({rows,counts,unions,cubes}))
