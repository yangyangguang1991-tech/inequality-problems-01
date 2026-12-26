'use strict'
const assert=require('node:assert/strict')
function C(n,k){
 if(k<0||k>n)return 0
 let u=1
 for(let i=1;i<=k;i++)u=u*(n+1-i)/i
 return u
}
const N=[3,6,7],weights=[[0,0,0,10],[0,1,7,9],[0,5,3,15],[0,6,2,6],[1,3,4,120]]
function kraw(n,a,b){
 let s=0
 for(let j=0;j<=b;j++)s+=(j&1?-1:1)*C(a,j)*C(n-a,b-j)
 return s
}
const prod=f=>N.reduce((t,n,i)=>t*f(n,i),1)
let tests=0,pairs=0,four=0
function moment(T){
 const den=160*prod((n,i)=>C(n,T[i]))
 const num=weights.reduce((s,w)=>s+w[3]*prod((n,i)=>kraw(n,w[i],T[i])),0)
 return [num,den]
}
assert.equal(weights.reduce((s,w)=>s+w[3],0),160)
for(const [a,b,c] of weights)assert([0,8].includes(a+b+c))
for(let a=0;a<=3;a++)for(let b=0;b<=4;b++)for(let c=0;c<=4;c++){
 const k=a+b+c
 if(k!==2&&k!==4)continue
 const [u,v]=moment([a,b,c])
 assert(u>=0&&u<=v)
 if(k===2){assert.equal(u,0);pairs+=v/160}
 if(k===4)four+=v/160
 tests++
}
assert.equal(pairs,120);assert.equal(four,1820)
const [u,v]=moment([2,2,0])
assert.equal(5*u,v)
let cb=0
for(let i=1;i<3;i++)for(let j=8;j<14;j++)for(let k=8;k<14;k++)
 if(j!==k&&(i^j^k)===0)cb++
assert.equal(cb,10)
assert.equal(60*u/v,12)
console.log(JSON.stringify({tests,pairs,four,cb,relaxed:60*u/v}))
