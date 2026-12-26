function check(idx,B,N,precision){let T=1n<<BigInt(precision),D=(x,y)=>x>=0n?x/y:-((-x+y-1n)/y),U=(x,y)=>-D(-x,y),I=(a,b=1)=>{a=BigInt(a)*T;b=BigInt(b);return[D(a,b),U(a,b)]},add=(x,y)=>[x[0]+y[0],x[1]+y[1]],neg=x=>[-x[1],-x[0]],sub=(x,y)=>add(x,neg(y)),q=(x,z)=>[D(x[0],BigInt(z)),U(x[1],BigInt(z))],times=(x,z)=>[x[0]*BigInt(z),x[1]*BigInt(z)],mul=(x,y)=>{let v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return[D(v.reduce((a,b)=>a<b?a:b),T),U(v.reduce((a,b)=>a>b?a:b),T)]},inv=x=>{if(x[0]<=0n)throw Error('bad denominator');return[D(T*T,x[1]),U(T*T,x[0])]};
let p=[I(7*B+idx,4*B)[0],I(7*B+idx+1,4*B)[1]],r=sub(p,I(1)),a=inv(p),s=sub(I(1),a),u=[I(0)],c=[I(1)],beta=[I(1)],h=I(1),S=Array.from({length:N+1},()=>I(0));
for(let m=1;m<=N;m++){h=q(mul(h,add(a,I(m-1))),m);u[m]=q(times(m%2?mul(h,inv(sub(I(2),a))):q(h,m+2),2),m+1);let v=mul(r,u[m]);
for(let k=1;k<m;k++)v=add(v,mul(mul(sub(q(times(p,k),m),I(1)),u[k]),c[m-k]));c.push(v);beta.push(q(mul(beta[m-1],add(r,I(m-1))),m))}
for(let m=0;m<=N;m++){let w=I(1);for(let j=1;j<=N-m+2;j++){w=q(mul(w,add(s,I(m+j-1))),j);if(j%2===0)S[m+j-2]=add(S[m+j-2],times(mul(c[m],w),2))}}
let min=null,at=-1;
for(let n=0;n<=N;n++){
  let v=I(0);for(let j=0;j<=n;j++)v=add(v,mul(S[j],beta[n-j]));
  if(v[0]<=0n)throw Error('nonpositive lower bound');
  let z=v[0]<<(130n-BigInt(n));
  if(min===null||z<min){min=z;at=n}
}
return [min,at]}
let best=null,box=-1,order=-1;
for(let i=0;i<64;i++){
  let [v,n]=check(i,64,99,112);
  if(best===null||v<best){best=v;box=i;order=n}
}
if(best!==6243467023131639840466215209782316772932945833516787414913586437292032n||box!==0||order!==98)throw Error("certificate mismatch");
console.log(String(best),box,order);
