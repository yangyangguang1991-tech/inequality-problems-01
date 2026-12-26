"use strict"
const assert=require("node:assert/strict")
const popcount = n => n ? (n&1)+popcount(n>>1) : 0
function coefficient(q){
  if(q===2)return [1n,2n]
  if(q===3)return [3n,8n]
  return [BigInt(q*(42-(q-2)*(q-3))),42n*(2n**BigInt(q))]
}
let functions=0,channels=0,checks=0
for(let n=1;n<=3;n++){
  const N=2**n, D=8n**BigInt(n)
  const noise=[[1],[2],[3]].map(([b])=>Array(n).fill(b))
  if(n>1)noise.push(Array.from({length:n},(_,i)=>[-3,1,0][i]))
  for(let mask=0;mask<2**N;mask++){
    if(popcount(mask)*2!==N)continue
    functions++
    for(const b of noise){
      channels++
      const s0=BigInt(Math.max(...b.map(Math.abs)))*D/4n
      const signal=Array.from({length:N},(_,x)=>{
        let s=0n
        for(let y=0;y<N;y++){
          let weight=1n
          for(let j=0;j<n;j++)weight*=BigInt(4+(((x^y)>>j)&1 ? -b[j] : b[j]))
          s+=mask&(1<<y) ? weight : -weight
        }
        return s
      })
      const varianceGap=BigInt(N)*s0*s0-signal.reduce((a,s)=>a+s*s,0n)
      assert(varianceGap>=0n)
      for(let q=2;q<=8;q++){
        const k=BigInt(q),sym=s=>(D+s)**k+(D-s)**k
        const gap=BigInt(N)*sym(s0)-signal.reduce((a,s)=>a+sym(s),0n)
        const [num,den]=coefficient(q)
        assert(gap*D*D*den>=varianceGap*BigInt(q-1)*(2n*D)**k*num)
        checks++
      }
    }
  }
}
// At q=1 and b=1/2, A_1=1/2 and the A_2/A_1 ratio relative to b is 8/15.
assert.equal(30n*(15n-8n),7n*2n*15n)
assert.equal(functions,78)
console.log(JSON.stringify({balancedTables:functions,channels,integerInequalities:checks,shannonNumerator:7,shannonDenominator:30}))
