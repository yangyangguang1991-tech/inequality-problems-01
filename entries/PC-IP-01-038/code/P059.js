'use strict'
const assert=require('node:assert/strict')
function walsh(a){
 const w=a.slice()
 for(let s=1;s<w.length;s*=2)for(let i=0;i<w.length;i++)if(!(i&s)){
   const j=i+s,t=w[i];w[i]+=w[j];w[j]=t-w[j]
 }
 return w
}
const abs=n=>n>=0n?n:-n
function profile(v){
 return v.flatMap((_,u)=>walsh(v.map((a,i)=>a*v[i^u])).map(abs))
}
const sum=v=>v.reduce((a,b)=>a+b,0n)
const moment=(v,p)=>sum(v.map(x=>x**BigInt(p)))
function checkThree(){
 const m=[0,1,1,2,1,2,2,3],n=[...m].sort()
 function planes(a){
   const w=Array(13).fill(0)
   for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let k=j+1;k<8;k++){
    const l=i^j^k
    if(l>k)w[a[i]+a[j]+a[k]+a[l]]++
   }
   return w
 }
 assert.deepEqual(planes(m),[0,0,0,0,3,0,8,0,3,0,0,0,0])
 assert.deepEqual(planes(n),[0,0,0,1,0,3,6,3,0,1,0,0,0])
 const weight=t=>4n**BigInt(3-t),X=profile(m.map(weight)),Y=profile(n.map(weight))
 assert.equal(X.filter(Boolean).length*8,216)
 assert.equal(Y.filter(Boolean).length*8,264)
 const norm=17n**3n
 assert.equal(X.filter(x=>x===norm).length*8,8)
 assert.equal(moment(Y,4)-moment(X,4),8n*168n*16n**3n*15n**3n*(16n**3n-1n))
 for(let u=1;u<7;u++){
   const a=n.map((_,i)=>i).filter(i=>i<(i^u)).map(i=>n[i]+n[i^u]).sort()
   assert.deepEqual(a,u<4?[1,2,4,5]:[2,3,3,4])
 }
}
checkThree()
function example(m,r,bits){
 const n=2**(m-1),h=Array(n).fill(0n)
 h[0]=BigInt(r)
 for(let j=1;j<n;j*=2)h[j]=1n
 h[n-1]=-1n
 const a=h.flatMap((v,i)=>{
  const g=(1n<<BigInt(bits))-BigInt(3*r*i)
  return [g+v,g-v]
 })
 const b=a.slice()
 ;[b[2*n-1],b[2*n-2]]=[b[2*n-2],b[2*n-1]]
 assert(b.every((v,i)=>v>0n&&(!i||v<=b[i-1])))
 return [profile(a),profile(b)]
}
let witnesses=[]
for(const p of [3,5]){
 const [x,y]=example(p+2,p+1,48)
 assert.equal(moment(x,2),moment(y,2))
 const gap=moment(x,p)-moment(y,p)
 assert(gap>0n)
 witnesses.push({p,d:p+2,gap:String(gap)})
}
// bounds for 2^288 log(n), natural logarithm, by the atanh series
const S=1n<<288n,len=110
function near(a,b){
 const c=a-b,d=a+b
 assert(c>=0n&&3n*c<=d)
 let h=c,k=d,lo=0n
 for(let j=0;j<len;j++){
   lo+=(2n*S*h)/(BigInt(2*j+1)*k)
   h*=c*c;k*=d*d
 }
 // rounding costs <len units. Tail <= 3 S / 3^(2 len+1) < 1.
 assert(3n*S<3n**BigInt(2*len+1))
 return [lo,lo+BigInt(len+1)]
}
const log2=near(2n,1n),cache=new Map()
function logBounds(n){
 if(!cache.has(n)){
  const j=BigInt(n.toString(2).length-1)
  cache.set(n,near(n,1n<<j).map((x,i)=>x+j*log2[i]))
 }
 return cache.get(n)
}
function der(x,upper){return sum(x.filter(Boolean).map(n=>n*n*logBounds(n)[upper]))}
const [x,y]=example(4,8,26)
assert.equal(moment(x,2),moment(y,2))
const margin=der(x,0)-der(y,1)
assert(margin>0n)
console.log(JSON.stringify({support:[216,264],witnesses,shannonLowerScaled:String(margin)}))
