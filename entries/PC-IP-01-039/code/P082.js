"use strict"
const assert=require("node:assert/strict")
const choose=n=>n*(n-1)/2,F=[0,0,0,0,1,1,3,7],S=[0,0,0,0,1,1,2,4]
const half=x=>Math.floor(x/2)
function total(k,l){return F[k]+F[l]+Math.min(choose(k)*half(l),choose(l)*half(k))}
function star(k,l){return S[k]+Math.min((k-1)*half(l),choose(l))}
function pair(k,l,same){return same?half(k-2)+half(l):Math.min(k-1,l-1)}
const cases=[]
let tests=0
for(const [k,l] of [[4,4],[5,3],[6,2],[7,1],[5,4],[6,3],[7,2]]){
 const n=k+l,at=tests
 for(let mask=1;mask<1<<n;mask++){
  let j=0,h=0
  for(let i=0;i<n;i++)if((mask>>i)&1){if(i<k)j++;else h++}
  const N=j+h
  if(N===5||N===6||N===9){
   assert(total(j,h)<=(N===9?14:F[N])); tests++
   if(N!==5)for(let i=0;i<n;i++)if(mask>>i&1){
    const s=i<k?star(j,h):star(h,j)
    assert(s<=(N===9?7:2));tests++
   }
  }
  if(N===7||N===9)for(let x=0;x<n;x++)if(mask>>x&1)for(let y=x+1;y<n;y++)if(mask>>y&1){
   const m=x<k?pair(j,h,y<k):pair(h,j,true)
   assert(m<=(N===9?3:2));tests++
  }
 }
 cases.push({k,l,total:total(k,l),stars:[star(k,l),star(l,k)],tests:tests-at})
}
console.log(JSON.stringify({tests,cases}))
