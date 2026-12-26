"use strict"
const assert=require('node:assert/strict')
let cases=[]
for(const R of [8,16,32]){
 const c=7
 const gap=Array.from({length:13},()=>Array(25).fill(0n))
 for(let v=1;v<R;v++){
  const start=()=>Array.from({length:R*2},()=>Array(25).fill(0n))
  let f=start();f[0][0]=1n
  for(let m=1;m<=12;m++){
   const g=start()
   for(let a=0;a<2*R;a++)for(let k=m-1;k<=2*m-2;k++)if(f[a][k])
   for(let x=0;x<R;x++){
    const y=x^v,flip=(x===c||y===c)?R:0,cost=(x&&y)?2:1
    g[a^x^flip][k+cost]+=f[a][k]
   }
   f=g
   if(m>=4&&!(m%2))for(let k=0;k<=2*m;k++)gap[m][k]+=2n*f[R+((m/2)%2?v:0)][k]
  }
 }
 for(let m=4;m<=12;m+=2){
  const first=gap[m].findIndex(x=>x!==0n)
  assert.equal(first,m+3)
  const lead=BigInt(2**m*m*(m-1)*(m-2)*7*(R/2-1)*(R/2-2)/6)
  assert.equal(gap[m][first],lead)
  cases.push({R,m,first,lead:String(lead),terms:gap[m].slice(first,2*m+1).map(String)})
 }
}
console.log(JSON.stringify({cases}))
