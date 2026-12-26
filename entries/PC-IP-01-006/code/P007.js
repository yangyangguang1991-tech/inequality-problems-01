function left7(){let fac=[1n],P=[[1n]];for(let i=1;i<=10;i++)fac.push(fac[i-1]*BigInt(i));function bin(n,k){return fac[n]/fac[k]/fac[n-k]}
for(let h=1;h<7;h++){let y=Array(h+1).fill(0n);P.at(-1).forEach((v,j)=>{y[j]+=BigInt(h)*v;y[j+1]+=v});P.push(y)}
let E=[1,21,175,735,1624,1764,720].map(BigInt),W=[1,-7,21,-35,35,-21,7,-1].map(BigInt);
function gen(N){let a=Array.from({length:7},()=>Array(10).fill(0n));for(let i=0;i<=6-N;i++)for(let k=1;k<=7;k++){let v=BigInt(7-N-i),w=W[i]*E[7-k];
function term(power,j,coeff){if(j>power)return 0n;return coeff*bin(power,j)*v**BigInt(power-j)*((-1n)**BigInt(j))}
for(let j=0;j<=9;j++){let z=term(k+2,j,4n*fac[9]/fac[k+2])+term(k+1,j,BigInt(2*N-7)*fac[9]/fac[k+1])+(j?term(k+1,j-1,2n*fac[9]/fac[k+1]):0n);
for(let h=0;h<k;h++)a[h][j]+=z*w*P[k-1][h]}}return a}let b=gen(0),out=[];
for(let N=0;N<7;N++){let a=gen(N),res=[];for(let h=0;h<7;h++)for(let m=0;m<=9;m++){let z=252n*b[h][0];for(let j=0;j<=m;j++)z-=a[h][j]*bin(m,j)*(252n/bin(9,j));res.push(z)}
if(res.some(x=>x<0n))throw Error('negative');out.push([res.filter(x=>x===0n).length,String(res.filter(x=>x>0n).reduce((x,y)=>x<y?x:y)),String(res.reduce((a,b)=>a+b,0n))])}return out}
console.log(left7());
