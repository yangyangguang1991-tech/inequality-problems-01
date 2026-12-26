"use strict"
const assert=require("node:assert/strict")
function gcd(a,b){while(b){let r=a%b;a=b;b=r}return a}
function q(a,b=1){
 a=BigInt(a);b=BigInt(b);assert(b>0n)
 let g=gcd(a<0n?-a:a,b)
 return [a/g,b/g]
}
const add=([a,b],[c,d])=>q(a*d+b*c,b*d)
const sub=([a,b],[c,d])=>q(a*d-b*c,b*d)
const mul=([a,b],[c,d])=>q(a*c,b*d)
const div=([a,b],[c,d])=>q(a*d,b*c)
const sm=(...args)=>args.reduce(add),pr=(...args)=>args.reduce(mul)
const pow=([a,b],n)=>[a**BigInt(n),b**BigInt(n)]
const lt=([a,b],[c,d])=>a*d<c*b
const min=(...x)=>x.reduce((a,b)=>lt(a,b)?a:b),max=(...x)=>x.reduce((a,b)=>lt(a,b)?b:a)
const zero=q(0),one=q(1),half=q(1,2),two=q(2),quarter=q(1,4),cap=q(147,1000)
const sq=x=>pow(x,2),bar=x=>sub(one,x),tw=x=>mul(two,x)
let stats
function start(){stats={segments:0,boxes:0,depth:0,margins:{}}}
function record(name,d){
 assert(d[0]>0n,name+" "+d.join("/"))
 let m=Number(d[0]*1000000n/d[1])
 stats.margins[name]=Math.min(m,stats.margins[name]??Infinity)
}
function pars(L,b){
 let n=sub(q(L),mul(b,sub(two,b))),f=q(1,L),beta=div(sq(b),n)
 return {f,beta,y:bar(beta),v:div(tw(b),n),w:sub(div(q(L),n),one),
         t:mul(bar(f),beta),ratio:div(q(L),n)}
}
function setup(L,m,b,c,D,R){
 let a=pars(L,b),z=pars(L,c),f=a.f,h=pow(half,m/2-1)
 let C=add(f,pr(bar(f),sm(pow(z.y,m),pow(a.w,m),mul(q(L/2-1),pow(a.v,m)))))
 if(D[0]){
  let T=add(z.t,D),d=mul(R,D)
  assert(lt(T,half)&&lt(d,z.y))
  record("rank",sub(bar(T),mul(half,z.ratio)))
  record("trace",sub(mul(sq(R),bar(T)),z.ratio))
  let loss=pr(R,sm(mul(q(m-1,2),d),pr(two,add(z.t,T),pow(add(z.v,d),m-3)),mul(q(2,m),pow(mul(q(4),d),m/2-1))))
  record("compression",sub(pow(sub(z.y,d),m-1),loss))
 }
 stats.segments++
 return {a,z,f,h,C,m,D}
}
function visit(i,j,depth,fn){
 const gain=fn(i,j)
 if(gain&&lt(zero,gain)){
  stats.boxes++;stats.depth=Math.max(stats.depth,depth);record("box",gain);return
 }
 assert(depth<12,"subdivide "+i+" "+j)
 let u=mul(half,add(i,j))
 visit(i,u,depth+1,fn);visit(u,j,depth+1,fn)
}
const small=[]
function low({a,z,f,h,C,m,D}){
 const p=q(324,1000),Q=q(1,5)
 const bound=c=>add(sq(c),mul(add(Q,h),bar(c)))
 record("diffuse",sub(C,max(add(h,mul(bar(h),Q)),bound(Q),bound(p))))
 record("smallGroup",sub(C,add(h,mul(bar(h),add(f,mul(sub(quarter,f),pow(a.y,m)))))))
 for(let g of [one,half]){
  let F=div(f,g),edge=mul(bar(F),a.beta),E=g===one?D:zero
  let P=mul(h,bar(g)),u0=add(F,mul(bar(F),pow(a.y,m)))
  visit(add(edge,E),half,0,(i,j)=>{
   let x=bar(i),u=bar(j)
   let r=min(cap,sub(j,mul(bar(tw(F)),a.beta)))
   if(g===one&&lt(mul(half,z.ratio),u)){
    let n=z.ratio,s=add(n,u)
    let amp=div(sq(sub(n,u)),add(s,div(pr(q(4),n,u),s)))
    r=min(r,max(mul(half,sub(j,a.t)),amp))
   }
   let l=sq(u),k=min(one,add(sq(x),mul(j,r))),A=mul(r,add(one,sub(x,r)))
   if(lt(l,A))return null
   let anti=pow(min(half,bar(sq(sub(u,r)))),m/2-1)
   let S=zero
   for(let v=0;v<m;v++)S=add(mul(z.y,S),pow(bar(tw(j)),v))
   let U=sub(u0,mul(max(E,sub(i,mul(bar(F),z.beta))),S))
   function conv(c){
    let w=c
    for(let k=4;k<=m;k+=2)w=add(A,mul(sub(c,A),w))
    return sm(mul(g,w),mul(P,c),mul(anti,bar(c)))
   }
   let ub=sm(mul(g,U),anti,mul(sub(P,anti),lt(P,anti)?l:k))
   return sub(C,min(ub,max(conv(l),conv(k))))
  })
 }
}
for(let [L,m,startB,endB,d] of [[8,4,340,500,42],[8,6,340,500,30],[8,8,340,500,16],[8,10,340,500,10],[8,12,340,500,8],[4,4,230,350,27],[4,6,230,390,22],[4,8,230,335,16],[4,10,230,335,10],[4,12,230,335,8]]){
 start()
 for(let i=startB;i<endB;i++)
  low(setup(L,m,q(i,500),q(i+1,500),q(d,1000),L===4?q(63,50):q(6,5)))
 small.push({L,m,startB,endB,d,...stats})
}
const four=[]
function dynamic(m,rates){
 let u=[q(1,8)]
 for(let a of rates){
  assert(!lt(a,zero)&&!lt(one,a))
  u.unshift(tw(u[0]))
 }
 for(let i=0;i<m;i++)u=u.map((v,j)=>j===rates.length?v:sub(v,mul(rates[j],sub(v,u[j+1]))))
 return u[0]
}
function plane({a,z,f,h,C,m,D},E){
 const shift=x=>mul(half,sub(pow(add(x,tw(E)),m),pow(x,m)))
 const noise=x=>sub(mul(half,add(pow(add(x,E),m),pow(sub(x,E),m))),pow(x,m))
 let L=mul(half,bar(pow(bar(tw(E)),m)))
 let cost=sm(shift(a.y),tw(noise(a.y)),shift(z.v),tw(noise(z.v)),mul(q(3),shift(z.w)),
             mul(q(6),pow(E,m)),pr(q(4),E,sub(two,E),pow(min(half,pr(q(4),E,bar(E))),m/2-1)))
 record("plane",sub(L,cost))
 record("bell",sub(a.beta,tw(E)))
 let j0=min(half,tw(add(a.t,D))),j1=min(half,max(tw(E),a.beta)),j2=tw(E)
 function gap(rates){return sub(C,add(h,mul(bar(h),dynamic(m,rates))))}
 if(m!==8){
  record("dynamic",gap([j0,j1,j2]));return
 }
 record("dynamic",min(gap([j2]),gap([j1,j2]),gap([half,half,j2])))
 visit(add(a.t,D),half,0,(i,j)=>{
  let u=dynamic(m,[tw(i),max(j1,tw(sub(i,cap))),j2])
  return sub(C,add(u,mul(h,bar(sq(bar(j))))))
 })
}
for(let [m,left,right,d,e] of [[8,200,222,22,48],[8,222,234,17,60],[8,234,249,13,67],[8,249,261,6,73],[8,261,300,0,77],[10,200,216,17,50],[10,216,228,14,60],[10,228,246,9,70],[10,246,300,0,75],[12,200,300,0,40],[14,200,300,0,40],[16,200,300,0,40],[18,200,300,0,40],[20,200,300,0,40],[22,200,300,0,40]]){
 start()
 for(let i=left*2;i<right*2;i++)
  plane(setup(4,m,q(i,600),q(i+1,600),q(d,1000),q(13,10)),q(e,1000))
 four.push({m,left,right,d,e,...stats})
}
const total=k=>small.concat(four).reduce((s,r)=>s+r[k],0)
console.log(JSON.stringify({segments:total("segments"),boxes:total("boxes"),small,four}))
