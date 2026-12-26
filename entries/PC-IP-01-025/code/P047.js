"use strict"
const assert = require("node:assert/strict")
const scale=10n**24n, low=(x,y)=>{assert(y>0n);return x>=0n?x/y:-((-x+y-1n)/y)}, up=(x,y)=>-low(-x,y)
const min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y)
function point(n,d=1){n=BigInt(n);d=BigInt(d);return [low(n*scale,d),up(n*scale,d)]}
const zero=point(0),one=point(1),two=point(2)
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],minus=(a,b)=>[a[0]-b[1],a[1]-b[0]]
const times=(a,b)=>{const t=[a[0]*b[0],a[1]*b[1],a[0]*b[1],a[1]*b[0]];return [low(min(t),scale),up(max(t),scale)]}
function over(a,b){if(b[1]<0n)return over(minus(zero,a),minus(zero,b));assert(b[0]>0n);return times(a,[low(scale*scale,b[1]),up(scale*scale,b[0])])}
const multiple=(a,n)=>times(a,point(n)), positive=a=>a[0]>0n
function iroot(n){assert(n>=0n);if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y}}
const sqrt=a=>[iroot(a[0]*scale),iroot(a[1]*scale)+1n]
const M=560,coeff=[]
// On [0,.9] the ratio of successive omitted terms is at most .92.
// The following integer comparisons bound the derivative series tail by 10^-15.
assert(90*(M+1)<=92*(M+1-3))
assert(13n*BigInt(M+1)**3n*9n**BigInt(M-2)*10n**15n<10n**BigInt(M-2))
for(let k=0;k<=3;k++){
  const row=[]
  for(let j=k;j<=M;j++){let f=1n;for(let h=0;h<k;h++)f*=BigInt(j-h);row.push(point(f,2*(2*j+1)))}
  coeff.push(row)
}
function entropy(u,k){
  assert(u[0]>=0n&&u[1]<=scale*9n/10n)
  let left=0n,right=0n
  for(let i=coeff[k].length-1;i>=0;i--){left=coeff[k][i][0]+left*u[0]/scale;right=coeff[k][i][1]+up(right*u[1],scale)}
  return [left,right+scale/10n**15n]
}
// Constant, linear, ... Taylor coefficients of square roots, products and reciprocals.
function rootseries(x){const y=[sqrt(x[0])];for(let k=1;k<x.length;k++){let t=x[k];for(let j=1;j<k;j++)t=minus(t,times(y[j],y[k-j]));y.push(over(t,multiple(y[0],2)))}return y}
function lowEnd(u,k){
  const X=[minus(one,u),point(-1),zero,zero].slice(0,k+1),w=rootseries(X)
  const z=rootseries(w.map((x,i)=>times(i?x:plus(x,one),point(1,2))))
  const h=w.map((_,i)=>w.slice(0,i+1).reduce((r,x,j)=>plus(r,times(x,z[i-j])),zero))
  const p=[over(one,h[0])]
  for(let i=1;i<=k;i++){let t=zero;for(let j=1;j<=i;j++)t=minus(t,times(h[j],p[i-j]));p.push(over(t,h[0]))}
  return p.map((x,i)=>multiple(x,[1,1,2,6][i]))
}
function hiEnd(u,k){
  const uu=times(u,u)
  return [plus(one,times(u,plus(point(7),times(u,plus(point(7),u))))),plus(point(7),plus(multiple(u,14),multiple(uu,3))),plus(point(14),multiple(u,6)),point(6)].slice(0,k+1)
}
function kapdiff(u){const l=lowEnd(u,1),h=hiEnd(u,1);return minus(over(l[1],l[0]),over(h[1],h[0]))}
const s=[point(69059045879668n,10n**14n)[0],point(69059045879670n,10n**14n)[1]]
assert(positive(minus(zero,kapdiff([s[0],s[0]])))&&positive(kapdiff([s[1],s[1]])))
const l=lowEnd(s,2),h=hiEnd(s,2),x=entropy(s,0),y=entropy(s,1),v=entropy(s,2)
const C=minus(x,over(times(y,l[0]),l[1]))
const prime=b=>minus(times(minus(x,C),b[2]),times(v,b[0]))
const a=over(prime(h),minus(prime(h),prime(l))),a0=point(84,100)
assert(positive(minus(C,point(37507373594,100000000000)))&&positive(minus(point(37507373595,100000000000),C)))
assert(positive(minus(a,point(90144490,100000000)))&&positive(minus(point(90144491,100000000),a)))
function combo(u,A,k){const p=lowEnd(u,k),q=hiEnd(u,k);return p.map((t,i)=>plus(times(A,t),times(minus(one,A),q[i])))}
function D(u,A){return over(minus(entropy(u,0),C),combo(u,A,0)[0])}
function N(u,A){const b=combo(u,A,1);return minus(times(minus(entropy(u,0),C),b[1]),times(entropy(u,1),b[0]))}
function Nsecond(u,A){const b=combo(u,A,3);return minus(plus(times(minus(entropy(u,0),C),b[3]),times(entropy(u,1),b[2])),plus(times(entropy(u,2),b[1]),times(entropy(u,3),b[0])))}
function tail(w,A){
  const w2=times(w,w),u=minus(one,w2),z=sqrt(times(plus(one,w),point(1,2))),q=hiEnd(u,1)
  let ab=zero
  for(let j=80;j>=0;j--)ab=plus(point(1,2*j+1),times(u,ab))
  const alpha=plus(times(A,plus(point(1,2),over(w,multiple(plus(one,w),4)))),times(times(minus(one,A),times(times(w,w2),z)),q[1]))
  const beta=plus(A,times(times(minus(one,A),times(w,z)),q[0]))
  return minus(times(times(multiple(u,2),minus(ab,multiple(C,2))),alpha),times(minus(one,times(w2,ab)),beta))
}
const leaves={}
function verify(label,left,right,f){
  let n=0
  function go(i,j,depth){const value=f([i,j]);if(positive(value)){n++;return}assert(depth<33,label+" failed at "+String(i));const k=(i+j)/2n;assert(i<k&&k<j);go(i,k,depth+1);go(k,j,depth+1)}
  go(left[0],right[1],0);leaves[label]=n
}
const pc=x=>point(x,100)
verify("N0",zero,pc(50),u=>N(u,a0))
verify("small-anchor",pc(50),pc(90),u=>minus(pc(11),D(u,a0)))
assert(positive(minus(D(pc(35),a0),pc(11))))
verify("large-anchor",zero,pc(20),u=>minus(D(u,a),point(1246,10000)))
assert(positive(minus(point(1246,10000),D(pc(35),a))))
verify("Nleft",pc(20),pc(64),u=>N(u,a))
verify("Nsecond",pc(64),pc(74),u=>Nsecond(u,a))
verify("Nright",pc(74),pc(90),u=>N(u,a))
for(const [tag,A] of [["tail0",a0],["tail1",a]])verify(tag,zero,point(317,1000),w=>tail(w,A))
console.log(JSON.stringify({sharp:"0.37507373594 < C < 0.37507373595",leaves}))
function valueK(u){
  let total=zero
  for(let j=48;j>=1;j--)total=times(u,plus(point(1,2*j*(2*j-1)),total))
  let power=one;for(let j=0;j<49;j++)power=times(power,u)
  const rem=over(power,multiple(minus(one,u),98*97))
  return [total[0],total[1]+rem[1]]
}
const rho=point(473,1000),u0=times(rho,rho),cube=times(u0,rho)
const t1=times(minus(multiple(rho,3),cube),point(1,2)),t2=times(plus(rho,cube),point(1,2))
const u1=times(t1,t1),u2=times(t2,t2),avg=(a,b)=>times(plus(a,multiple(b,3)),point(1,4))
const majorityRatio=over(minus(valueK(u0),avg(valueK(u1),valueK(u2))),minus(u0,avg(u1,u2)))
assert(positive(minus(majorityRatio,point(48851332,100000000)))&&positive(minus(point(48851333,100000000),majorityRatio)))
console.log(JSON.stringify({majority:"0.48851332 < R < 0.48851333"}))
