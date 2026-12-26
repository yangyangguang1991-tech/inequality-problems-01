"use strict"
const assert=require("node:assert/strict")
function gcd(a,b){return b?gcd(b,a%b):a<0n?-a:a}
function p(a,b=1n){a=BigInt(a);b=BigInt(b);assert(b>0n);const g=gcd(a,b);return [a/g,b/g]}
function mul(...v){return v.reduce(([a,b],[c,d])=>p(a*c,b*d),p(1))}
function add(...v){return v.reduce(([a,b],[c,d])=>p(a*d+b*c,b*d),p(0))}
const neg=([a,b])=>[-a,b],lt=([a,b],[c,d])=>a*d<b*c
const pow=(x,n)=>mul(...Array(n).fill(x))
function sh(x,first=1){
 assert(lt(p(0),x)&&lt(x,p(1)))
 let term=p(1),s=p(0)
 for(let j=1;j<=23;j++){
  term=mul(term,x,p(1,j))
  if(j%2&&j>=first)s=add(s,term)
 }
 return add(s,mul(term,p(2,24)))
}
const L=p(203,500)
const logThreeHalvesUpper=mul(p(2),add(p(1,5),p(1,375),mul(pow(p(1,5),5),p(1,5),p(25,24))))
assert(lt(logThreeHalvesUpper,L))
assert(lt(p(69,100),mul(p(2),add(p(1,3),p(1,81)))))
const r=add(mul(p(1,4),pow(sh(L),2)),mul(p(2),L),mul(p(4,3),pow(L,3)))
const d=add(mul(p(2,3),p(40,3),pow(L,3)),mul(p(54),sh(mul(p(2),L),5)))
assert(lt(r,p(19,20)));assert(lt(d,p(4,5)))
const w=add(mul(p(4),L),p(-69,100))
assert(lt(mul(p(1,2),w),p(4671,10000)))
const x=p(4671,10000)
assert(lt(sh(x),mul(x,p(26,25))))
assert(lt(p(2),pow(p(283,200),2)))
const loss=mul(p(2),p(283,800),pow(p(26,25),3),p(4,27),pow(w,3))
assert(lt(loss,p(1,10)))
assert(lt(mul(p(168),p(1,10)),mul(p(96),p(1,5))))
assert(lt(p(4*4*2*4*28),p(60*60)))
assert(lt(p(4*4*2*70),p(48*48)))
console.log(JSON.stringify({logBound:"203/500",rowCost:"<19/20",oddCost:"<4/5",overlapCost:"<1/10",netSaving:"12/5"}))
