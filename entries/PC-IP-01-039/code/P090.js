"use strict"
const assert=require("node:assert/strict")
const square=x=>x*x
function walsh(v){
 for(let d=1;d<v.length;d*=2)
  for(let i=0;i<v.length;i++)if(!(i&d)){
   const u=v[i],w=v[i|d]
   v[i]=u+w;v[i|d]=u-w
  }
}
function ones(x){let k=0;while(x){k++;x&=x-1}return k}
function basis(labels){
 let slots=new Map()
 for(let x of labels)while(x){
  let b=x&-x
  if(!slots.has(b)){slots.set(b,x);break}
  x^=slots.get(b)
 }
 return Array.from(slots.values())
}
let rows=[],relations=0,sums=0,bell=0
for(let D of [4,8])for(let low of [0,1,2,3,4])for(let mode=0;mode<4;mode++){
 const R=2*D,G=R*R
 let psi=new Map()
 function put(i,j,r,s=0){if(r||s)psi.set(i*R+j,[r,s])}
 for(let i=0;i<D;i++)put(i,i,25*(i===D-1?low:5))
 if(mode&1){
  put(0,0,45+16*low);put(D-1,D-1,80+9*low)
  put(0,D-1,0,12*(low-5));put(D-1,0,0,12*(5-low))
 }
 if(mode&2){
  put(1,1,45);put(D,D,80)
  put(1,D,0,-60);put(D,1,0,60)
 }
 const norm=Array.from(psi.values()).reduce((s,[x,y])=>s+x*x+y*y,0)
 assert.equal(norm,625*((D-1)*25+low*low))
 const den=BigInt(norm)
 const table=new Map(),high=[]
 for(let a=0;a<G;a++){
  let re=Array(G).fill(0),im=Array(G).fill(0)
  for(let [i,[x,y]] of psi){
   let [p,v]=psi.get(i^a)||[0,0]
   re[i]=p*x+v*y;im[i]=p*y-v*x
  }
  walsh(re);walsh(im)
  for(let b=0;b<G;b++){
   let z=Math.abs(re[b])+Math.abs(im[b])
   if(!z)continue
   assert(!(re[b]&&im[b])&&z<=norm)
   table.set(a*G+b,[re[b],im[b]])
   if(2*z*z>norm*norm)high.push(a*G+b)
  }
 }
 const local=u=>[(Math.floor(u/G/R)*R+Math.floor(u%G/R)),(Math.floor(u/G)%R*R+u%R)]
 const symp=(x,y)=>ones((x>>Math.log2(R))&y)+ones((y>>Math.log2(R))&x)
 const labels=high.map(local)
 const K=basis(labels.map(([x,y])=>x^y))
 for(let [x,y] of labels)for(let z of K){
  assert(!((symp(x,z)|symp(y,z))&1));relations++
 }
 const code=[[0,0]]
 for(let w of basis(high)){
  let a=Math.floor(w/G),b=w%G
  for(let i=code.length-1;i>=0;i--){
   const [v,c]=code[i]
   code.push([w^v,(c+ones(a&b)+2*ones(v%G&a))%4])
  }
 }
 let size=code.length
 const probs=code.map(([u,c])=>{
  let [x,y]=table.get(u)||[0,0]
  assert([y,x,-y,-x][c]===0)
  return [x,-y,-x,y][c]
 })
 walsh(probs)
 assert(Math.min(...probs)>=0)
 let scale=BigInt(size)*den
 assert.equal(BigInt(probs.reduce((a,b)=>a+b)),scale)
 let sorted=probs.slice().sort((x,y)=>y-x)
 let first=BigInt(sorted[0]),second=BigInt(sorted[1]||0)
 assert(1000n*second<147n*scale)
 let collision=probs.reduce((s,x)=>s+square(BigInt(x)),0n)
 let H=new Set(code.map(([u])=>u))
 let central=new Set()
 for(let u of table.keys()){
  if(code.every(([v])=>!((ones(Math.floor(u/G)&v)+ones(Math.floor(v/G)&u))&1)))central.add(u)
 }
 for(let m of [2,4,6,8]){
  let k=BigInt(m),tot=0n,base=0n,cent=0n
  for(let [u,[x,y]] of table){
   let v=BigInt(Math.abs(x)+Math.abs(y))**k
   tot+=v;if(H.has(u))base+=v;if(central.has(u))cent+=v
  }
  let normal=BigInt(G)*den**k
  if(m===2){
   assert.equal(tot,normal);assert.equal(cent*square(scale),collision*normal)
   assert.equal(base*BigInt(G),cent*BigInt(size))
  }else{
   let cap=(square(scale)-square(first-second))**(k/2n-1n)
   assert((tot-cent)*scale**k<=normal*cap*(square(scale)-collision))
   assert((cent-base)*square(scale)*BigInt(G)*2n**(k/2n-1n)<=normal*collision*BigInt(G-size))
   sums++
  }
 }
 if(size===G&&R===D*2**K.length){
  let diff=labels.map(([x,y])=>x^y).find(z=>z)
  assert(diff)
  if(diff<R){
   let traces=[0,0]
   for(let i=0;i<R;i++)traces[ones(i&diff)%2]+=psi.get(i*R+i)?.[0]||0
   assert.equal(BigInt(Math.max(...traces)**2)*scale,first*BigInt(D)*den)
   bell++
  }
 }
 rows.push({D,low,mode,group:size,total:G,first:String(first),second:String(second),scale:String(scale)})
}
console.log(JSON.stringify({examples:rows.length,sums,relations,bell,types:[...new Set(rows.map(x=>x.total/x.group))].sort((a,b)=>a-b),rows}))
