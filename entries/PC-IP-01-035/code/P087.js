"use strict"
const assert=require("node:assert/strict")
const gcd=(a,b)=>b?gcd(b,a%b):a
function q(a,b=1){
 a=BigInt(a);b=BigInt(b);assert(b>0n)
 const g=gcd(a<0n?-a:a,b)
 return [a/g,b/g]
}
const add=([a,b],[c,d])=>q(a*d+b*c,b*d)
const sub=([a,b],[c,d])=>q(a*d-b*c,b*d)
const mul=(...u)=>u.reduce(([a,b],[c,d])=>q(a*c,b*d),q(1))
const div=([a,b],[c,d])=>q(a*d,b*c)
const pow=([a,b],n)=>q(a**BigInt(n),b**BigInt(n))
let comparisons=0
const lt=(x,y)=>{comparisons++;assert(sub(x,y)[0]<0n,x+" vs "+y)}
const one=q(1),A=q(14,15),B=q(6,7)
const comp=x=>sub(one,x),tw=x=>mul(q(2),x)
function S(t,a,m){
 const z=comp(tw(t))
 let v=q(0)
 for(let i=0;i<m;i++)v=add(mul(v,z),pow(a,i))
 return v
}
const u=t=>mul(t,sub(q(2),t))
function P(t){return sub(mul(sub(t,q(1,15)),S(t,A,4)),mul(q(1,2),u(t)))}
// Homogenize using (1+z)^4 P((lo+hi z)/(1+z)), then read all five coefficients.
const lo=q(1,9),hi=q(21,50),coeff=[]
function product(...a){
 let p=[one]
 for(let [x,y] of a){
  const r=Array.from({length:p.length+1},()=>q(0))
  p.forEach((v,i)=>{r[i]=add(r[i],mul(x,v));r[i+1]=add(r[i+1],mul(y,v))})
  p=r
 }
 return p
}
const H=[one,one],T=[lo,hi],Z=T.map(t=>comp(tw(t)))
const negative=product(T,T.map(t=>sub(q(2),t)),H,H)
const positive=Array.from({length:4},(_,k)=>product(T.map(t=>sub(t,q(1,15))),...Array(3-k).fill([A,A]),...Array(k).fill(Z)))
const bin=[1,4,6,4,1]
for(let i=0;i<=4;i++){
 let c=positive.reduce((s,p)=>add(s,p[i]),q(0))
 coeff.push(div(sub(c,mul(q(1,2),negative[i])),q(bin[i])))
 lt(q(0),coeff[i])
}
for(let i=0;i<=8;i++){
 let z=q(i,8)
 let value=coeff.reduce((s,c,j)=>add(s,mul(c,q(bin[j]),pow(z,j),pow(comp(z),4-j))),q(0))
 assert.deepEqual(value,P(add(mul(lo,comp(z)),mul(hi,z))))
}
for(let m of [4,6,8])lt(comp(pow(A,m)),mul(q(1,2),comp(q(1,2**(m/2-1)))))
lt(q(1,16),mul(sub(q(1,4),q(1,15)),pow(A,9)))
lt(tw(comp(pow(A,4))),q(4872,10000))
lt(q(3,16),mul(sub(q(21,50),q(1,15)),pow(A,5)))
lt(q(1,64),mul(q(1,8),pow(B,13)))
lt(q(1,8),div(sub(q(17,100),q(1,8)),u(q(17,100))))
const bounds=[]
for(const [a,t,m,h0,R,Z] of [
 [A,q(1,9),4,false,q(46,100),q(1,30)],
 [B,q(17,100),14,true,one,q(9,1000)],
 [B,q(135,1000),14,false,q(64,100),q(33,10000)]]){
 const h=mul(q(4),t,comp(t))
 const r=h0?q(1,2):h
 if(h0)lt(r,h);else lt(h,q(1,2))
 const first=div(mul(u(t),pow(r,m/2-1)),S(t,a,m)),ratio=div(r,pow(a,2))
 lt(first,Z);lt(ratio,R)
 bounds.push([first.join("/"),ratio.join("/")])
}
lt(q(4,3),mul(q(865,1000),q(25,16)))
for(const [m,a,d,v,t,r,z,h] of [
 [4,A,q(1,24),q(3,10),add(q(1,9),q(1,15)),q(46,100),q(89,100),q(53,100)],
 [14,B,q(4125,1000000),q(44,100),q(26,100),q(64,100),q(85,100),q(4,100)]]){
 lt(z,sub(a,d));lt(mul(q(4,3),comp(a)),pow(v,2))
 const w=add(v,tw(d))
 const plus=add(mul(q(5*(m-1),8),d),add(mul(q(5),t,pow(w,m-3)),mul(q(5,2*m),pow(mul(q(4),d),m/2-1))))
 lt(plus,h);lt(h,pow(z,m===4?3:17))
 lt(mul(q(m+1,m-1),r),one)
 lt(mul(m===4?q(5,3):q(19,17),r),pow(z,2))
 lt(pow(w,2),pow(z,2));lt(mul(q(4),d),pow(z,2))
}
const e=q(22,10000)
lt(div(q(4,2048),comp(mul(q(3),pow(B,23)))),e)
lt(mul(q(24),e),q(53,1000))
lt(q(28,3),pow(q(31,10),2))
lt(add(B,mul(q(41,10),e)),q(867,1000))
lt(add(q(2,3),mul(q(9),e)),q(687,1000))
const cost=add(mul(q(32,24),e),add(mul(q(213,10),pow(q(867,1000),23)),mul(q(549,10),pow(q(687,1000),23))))
lt(cost,q(82,100))
console.log(JSON.stringify({comparisons,coeff:coeff.map(c=>c.join("/")),bounds,upper:cost.join("/")}))
