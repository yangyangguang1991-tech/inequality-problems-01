'use strict'
const assert=require('node:assert/strict')
function verifyS1(){
 const words=[]
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)for(let c=0;c<2;c++)for(let d=0;d<2;d++)
  words.push([a,b,c,d,a^b^c,a^b^d,a^c^d,b^c^d].reduce((s,x)=>2*s+x,0))
 const transitions=Array.from({length:256},(_,h)=>
  Array.from({length:256},(_,k)=>{
   let r={}
   for(let w of words)if(!(k&w&~h)){
    let m=k&~(h^w)
    r[m]=(r[m]||0)+1
   }
   return Object.entries(r).map(([m,n])=>[+m,BigInt(n)])
  }))
 function F([a,b,c,d]){
  let E=[a,b,c,d,c,d,d,d].map(x=>x-1),h=1
  while(h*2<d)h*=2
  let S=new Map([[255,1n]])
  for(;h>0;h>>=1){
   let t=E.reduce((s,x)=>s*2+!!(x&h),0),N=new Map()
   for(let [m,n] of S)for(let [j,v] of transitions[t][m])
    N.set(j,(N.get(j)||0n)+v*n)
   S=N
  }
  return [...S.values()].reduce((s,a)=>s+a,0n)
 }
 let mx=0,peak=0
 function rec(l,u,d){
  if(d>32||u[3]>1024)throw Error('cut')
  mx=Math.max(mx,d);peak=Math.max(peak,u[3])
  if(9n*F(l)>=u.reduce((s,x)=>s*BigInt(x),5n))return 1
  let j=3
  for(let i=2;i>=0;i--)if(u[i]*l[j]>u[j]*l[i])j=i
  if((l[j]+u[j])&1){l=l.map(x=>x+x);u=u.map(x=>x+x)}
  let t=(l[j]+u[j])/2,v=u.slice(),s=l.slice()
  for(let i=j;i>=0;i--)v[i]=Math.min(v[i],t)
  for(let i=j;i<4;i++)s[i]=Math.max(s[i],t)
  return rec(l,v,d+1)+rec(s,u,d+1)
 }
 let count=0,L=[]
 for(let i=1;i<=8;i*=2)for(let j=1;j<=8;j*=2)if(i*j>1){
  let n=rec([1,1,i,i*j],[2,2,2*i,2*i*j],0)
  count+=n;L.push(n)
 }
 assert.deepEqual(L,[20985,2527,1378,86587,4155,1596,1149,3605,1494,822,667,1761,1053,640,515])
 assert.deepEqual([mx,peak,count],[24,1024,128934])
 console.log(JSON.stringify({mx,peak,count,L}))
}
function verifyS2(){
 function eq(a,b,c,d,h){
  if(!a||!b||!c||!d)return 0
  if(a===h||b===h||c===h||d===h)return (a*b*c*d)/h
  let p=h/2
  if(a<=p){
   if(b<=p){
    if(c<=p)return d<=p?eq(a,b,c,d,p):a*b*c
    return a*b*p+eq(...[a,b,c-p,d-p].sort((x,y)=>x-y),p)
   }
   let f=b-p,g=c-p,j=d-p
   return a*(p*p+f*g+f*j+g*j)
  }
  a-=p;b-=p;c-=p;d-=p
  return p*(p*p+a*b+(a+b)*(c+d)+c*d)+eq(a,b,c,d,p)
 }
 for(let a=0;a<=16;a++)for(let b=a;b<=16;b++)
 for(let c=b;c<=16;c++)for(let d=c;d<=16;d++){
  let q=0
  for(let i=0;i<a;i++)for(let j=0;j<b;j++)for(let k=0;k<c;k++)
   q+=((i^j^k)<d)
  assert.equal(q,eq(a,b,c,d,16))
 }
 const mat=[]
 for(let j=1;j<=5;j++){
  let r=[1,2,3,4,5].filter(x=>x!=j)
  for(let k=1;k<4;k++)mat.push([0,j,r[0],r[k],...r.filter(x=>x!==r[0]&&x!==r[k])])
 }
 const planes=[]
 for(let m=1;m<8;m++)for(let z=0;z<2;z++){
  let q=[]
  for(let w=0;w<8;w++){
   let t=w&m
   if(((t^(t>>1)^(t>>2))&1)==z)q.push(w)
  }
  planes.push(q)
 }
 const qs=mat.map(p=>{
  p.push(5,5)
  return planes.map(q=>q.map(x=>p[x]).sort().reduce((v,i)=>v*6+i,0))
 })
 const decoding=Array.from({length:1296},(_,k)=>
  [Math.floor(k/216),Math.floor(k/36)%6,Math.floor(k/6)%6,k%6])
 let n=0,mx=0,old=0,extra=0,peak=0
 const rec=(l,u,h,M,d)=>{
  if(h>1024||d>45)throw Error('cut')
  peak=Math.max(peak,h);mx=Math.max(mx,d)
  let a=u.map(x=>x+h),b=a.map(BigInt),w=u.map(BigInt)
  let hh=h*h*h,t=BigInt(hh),N=[],cache=[]
  function q(i,j,k){return b[i]*b[j]*b[k]*(t+w[i]*w[j]*w[k])}
  for(let id of M){
   let m=hh
   for(let i of qs[id]){
    if(cache[i]===undefined){
     let [I,J,K,L]=decoding[i]
     cache[i]=eq(l[I],l[J],l[K],l[L],h)
    }
    m+=cache[i]
   }
   let [I,J,K,L,P,Q]=mat[id]
   let f=a[I]*a[K]*a[P]*a[Math.min(J,L,Q)]
   if(5*f<=9*m*h){old++;continue}
   let y=9n*BigInt(m)*t,lim=y*y
   if(25n*q(I,K,P)*q(J,L,Q)<=lim||
      25n*q(I,K,Q)*q(J,L,P)<=lim||
      25n*q(I,L,P)*q(J,K,Q)<=lim||
      25n*q(I,L,Q)*q(J,K,P)<=lim)extra++
   else N.push(id)
  }
  if(!N.length){n++;return}
  let j=5
  for(let i=4;i>=0;i--)if(a[i]*(l[j]+h)>a[j]*(l[i]+h))j=i
  if((u[j]+l[j])&1){h*=2;u=u.map(x=>2*x);l=l.map(x=>2*x)}
  let mid=(u[j]+l[j])>>1
  let v=u.slice(),s=l.slice()
  for(let i=j;i>=0;i--)v[i]=Math.min(mid,v[i])
  for(let i=j;i<6;i++)s[i]=Math.max(mid,s[i])
  rec(l,v,h,N,d+1);rec(s,u,h,N,d+1)
 }
 rec(Array(6).fill(0),Array(6).fill(1),1,mat.map((_,i)=>i),0)
 assert.deepEqual([n,mx,old,extra,peak],[577726,38,844246,5542185,1024])
 console.log(JSON.stringify({n,mx,old,extra,peak}))
}
verifyS1()
verifyS2()
