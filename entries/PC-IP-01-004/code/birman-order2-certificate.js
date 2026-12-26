function audit(N,S,start,stop){
const B=1n<<192n,zero=[0n,0n],I=n=>[BigInt(n)*B,BigInt(n)*B],one=I(1);
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ce=(a,b)=>-fl(-a,b);
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],minus=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const min=x=>x.reduce((t,v)=>t<v?t:v),max=x=>x.reduce((t,v)=>t>v?t:v);
const mul=(a,b)=>{let v=[a[0]*b[0],a[1]*b[1],a[1]*b[0],a[0]*b[1]];return [fl(min(v),B),ce(max(v),B)]};
const div=(a,b)=>{if(b[0]<=0n)throw Error("bad denominator");let v=[fl(B*B,b[1]),ce(B*B,b[0])];return mul(a,v)};
const di=(a,k)=>[fl(a[0],BigInt(k)),ce(a[1],BigInt(k))],si=(a,k)=>[a[0]*BigInt(k),a[1]*BigInt(k)];
let low=B,hit=null;for(let t=start;t<stop;t++){
let P=[fl(BigInt(7*S+t)*B,BigInt(4*S)),ce(BigInt(7*S+t+1)*B,BigInt(4*S))],r=minus(P,one),s=minus(one,div(one,P)),U=[one],Q=[one],A=Array(N+1).fill(zero),b=[one];
for(let j=1;j<=N;j++){let V=mul(U[j-1],minus(I(j),s));U[j]=j%2?div(V,plus(one,s)):di(mul(V,plus(one,s)),(j+1)*(j+2));let v=zero;for(let m=1;m<=j;m++)v=plus(v,mul(minus(di(si(P,m),j),one),mul(U[m],Q[j-m])));Q[j]=v;b[j]=di(mul(b[j-1],plus(r,I(j-1))),2*j);}
for(let m=0;m<=N;m++){let w=di(mul(mul(Q[m],plus(s,I(m))),plus(s,I(m+1))),1n<<BigInt(m));for(let j=1;m+2*j-2<=N;j++){let n=m+2*j-2;A[n]=plus(A[n],w);w=di(mul(mul(w,plus(s,I(m+2*j))),plus(s,I(m+2*j+1))),4*(2*j+1)*(2*j+2))}}
for(let n=0;n<=N;n++){let w=zero;for(let j=0;j<=n;j++)w=plus(w,mul(A[n-j],b[j]));if(w[0]<low){low=w[0];hit=[t,n]}}}
return {lo:low.toString(),m:hit,approx:Number(low)/Number(B),S,start,stop,N}}

// Verify intervals for every p in [7/4, 2] and every k=0,...,99.
// Each interval endpoint is an integer in units of 2^(-192).
const result=audit(99,128,0,128); if(BigInt(result.lo)<=0n) throw Error("certificate failed"); console.log(result);

