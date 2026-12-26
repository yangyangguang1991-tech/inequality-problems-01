'use strict'
const assert=require('node:assert/strict')
const cert={
 '301':[
  [3,{w0:1344,L0:256}],
  [1,{w0:2688,L0:512}],
  [1,{w0:5888,K:64,L0:1152,T0:112}],
  [3,{w0:18432,w3:192,K:384,L0:4352,T0:1536,L1:192,L3:64}],
  [1,{w0:3368,w3:192,K:64,L0:1152,T0:742,L1:160,T1:30,L2:16,L3:64}],
  [1,{w0:1104,w3:192,L0:512,T0:396,L1:128,T1:60,L2:32,L3:64}],
  [99,{w0:13824,w3:693,K:300,L0:7848,R0:2112,T0:8766,L1:2512,R1:1012,T1:2286,L2:672,R2:456,R3:132}]],
 '312':[
  [99,{w0:13824,w3:693,K:300,L0:7848,R0:2112,T0:8766,L1:2512,R1:1012,T1:2286,L2:672,R2:456,R3:132}],
  [15,{w0:7632,w3:1260,K:48,L0:7584,R0:2880,T0:10260,L1:2944,R1:1744,T1:3204,L2:672,R2:864,R3:240}],
  [5,{w0:10552,w3:2100,K:8,L0:6384,R0:3520,T0:8390,L1:3104,R1:2104,T1:4494,L2:1072,R2:1104,R3:400}],
  [9,{w0:46464,w3:10080,L0:15360,R0:12096,T0:17616,L1:8768,R1:7808,T1:17040,L2:3712,R2:4480,R3:1920}],
  [3,{w0:21696,w3:5040,L0:3840,R0:4224,T0:2784,L1:2432,R1:3008,T1:6480,L2:1152,R2:1920,R3:960}],
  [3,{w0:14976,w3:3840,L0:1536,R0:2304,L1:1024,R1:1792,T1:3776,L2:512,R2:1280,T2:64,R3:768}],
  [9,{w0:8640,w3:2784,L0:768,R0:1536,L1:512,R1:1280,T1:2368,L2:256,R2:1024,T2:416,R3:768}]],
 '402':[
  [1,{w0:1792,L0:256}],
  [1,{w0:14336,L0:2048}],
  [3,{w0:124928,L0:21504,T0:6400,L1:1024}],
  [1,{w0:49152,L0:14336,T0:12800,L1:2048}],
  [1,{w0:14336,w4:2048,L0:17920,T0:27776,L1:5120,T1:1408,L2:512,L4:512}],
  [1,{L0:14336,R0:2048,T0:27136,L1:6656,R1:512,T1:5632,L2:2048}],
  [3,{L0:21504,R0:9216,T0:46848,L1:13824,R1:4608,T1:20480,L2:7680,R2:1536,T2:4864,L3:3072}],
  [3,{L0:6144,R0:6144,T0:16896,L1:4608,R1:4608,T1:11264,L2:3072,R2:3072,T2:5632,L3:1536,R3:1536}],
  [3,{L0:768,R0:1536,T0:2880,L1:576,R1:1344,T1:2368,L2:384,R2:1152,T2:1856,L3:192,R3:960,T3:1344,R4:768}]]
}
function choose(n,k){if(k<0||k>n)return 0;let v=1;for(let j=1;j<=k;j++)v=v*(n+1-j)/j;return v}
let checks=0,count=0
for(const code of ['301','312','402']){
 const [n,l,r]=[...code].map(Number)
 const I=Array.from({length:n+1},(_,i)=>i)
 const M=n===3?[1,6,6,1]:[1,0,12,0,1]
 const rows=cert[code];assert.equal(rows.length,2*n+1)
 for(let k=0;k<=2*n;k++){
  // v(p) is coefficient of s^k in (l+r*s)^p (2+2*s)^(2n-p)
  function v(p){
   let z=0
   for(let a=0;a<=p;a++)z+=choose(p,a)*r**a*l**(p-a)*choose(2*n-p,k-a)
   return BigInt(z*2**(2*n-p))
  }
  const [den,y]=rows[k],D=BigInt(den)
  assert(D>0n);for(const h of Object.values(y))assert(Number.isSafeInteger(h)&&h>0)
  // test affine slack on constant and all coordinates
  const N=n+1+(n+1)*(n+2)/2
  for(let point=0;point<=N;point++){
   let h=0;const next=()=>BigInt(point===h++)
   const b=next(),w=I.map(next),d=I.map(()=>I.map(()=>0n))
   for(const i of I)for(const j of I)if(i<=j)d[i][j]=d[j][i]=next()
   assert.equal(h,N+1)
   const slack={w0:b-w[0],['w'+n]:b-w[n]}
   if(n===3)slack.K=6n*b+w[1]-6n*d[0][0]-d[1][1]
   let f=56n*b*v(n)
   for(const i of I){
    f+=v(2*i)*(7n*b*BigInt(M[i])-3n*w[i])
    slack['T'+i]=BigInt(choose(n,i)*choose(8-n,3-i))*b-BigInt(4-i)*w[i]-BigInt(i+1)*(w[i+1]||0n)
    slack['L'+i]=slack['R'+i]=BigInt(n)*w[i]
    for(const j of I){
     f-=4n*v(i+j)*d[i][j]
     slack['L'+i]-=BigInt(n-j)*d[i][j]
     slack['R'+i]-=BigInt(j)*d[i][j]
    }
   }
   let z=D*f
   for(const [name,h] of Object.entries(y))z-=BigInt(h)*slack[name]
   assert(point===0?z===0n:z>=0n)
   checks++
  }
  count++
 }
}
console.log(JSON.stringify({count,checks}))
