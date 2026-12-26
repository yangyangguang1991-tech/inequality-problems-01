'use strict'
const assert=require('node:assert/strict')
// A linear map on four binary variables takes its eight values on the odd masks.
const forms=[1,2,4,8,7,11,13,14]
function parity(x){x^=x>>2;x^=x>>1;return x&1}
const words=Array.from({length:16},(_,w)=>forms.reduce((a,t,i)=>a+(parity(t&w)<<i),0))
const adj=Array.from({length:256},(_,mask)=>{
 const m=new Map()
 for(const a of words)m.set(a&mask,(m.get(a&mask)||0)+1)
 return [...m]
})
function count(r){
 const [a,b,c,d]=r,cap=[a,b,c,d,c,d,d,d]
 let states=new Map([[255,1n]])
 for(let bit=31-Math.clz32(d);bit>=0;bit--){
  const M=cap.reduce((s,v,i)=>s+(((v>>bit)&1)<<i),0),next=new Map()
  for(const [mask,v] of states){
   for(const [j,m] of adj[mask])if(!(j&~M)){
    const k=(mask&~M)|j
    next.set(k,(next.get(k)||0n)+BigInt(m)*v)
   }
  }
  states=next
 }
 return states.get(0)||0n
}
assert.equal(count([43,43,43,43]),1487389n)
let peak=0,depth=0
function cover(l,u,k){
 assert(u[3]<(1<<24)&&k<=80)
 peak=Math.max(peak,u[3]);depth=Math.max(depth,k)
 if(5n*u.map(BigInt).reduce((a,b)=>a*b)<=9n*count(l))return 1
 let j=0
 for(let i=1;i<4;i++)if((u[i]-l[i])*l[j]>=(u[j]-l[j])*l[i])j=i
 if((u[j]-l[j])%2){l=l.map(x=>2*x);u=u.map(x=>2*x)}
 const t=(l[j]+u[j])/2
 return cover(l,u.map((x,i)=>i<=j?Math.min(x,t):x),k+1)+cover(l.map((x,i)=>i>=j?Math.max(x,t):x),u,k+1)
}
const leaves=[]
for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i+j){
 const l=[1,1,2**i,2**(i+j)]
 leaves.push(cover(l,l.map(x=>2*x),0))
}
console.log(JSON.stringify({leaves,peak,depth,total:leaves.reduce((a,b)=>a+b)}))
