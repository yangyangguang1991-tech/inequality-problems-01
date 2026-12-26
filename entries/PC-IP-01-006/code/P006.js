function qcert(){
 const D=65536n,S=1n<<40n,E=[1n,21n,175n,735n,1624n,1764n,720n],W=[1n,-7n,21n,-35n,35n,-21n,7n,-1n],P=[[1n]],J=[];
 for(let k=1;k<=7;k++){if(k>1){let v=P[k-2],out=Array(k).fill(0n);for(let h=0;h<v.length;h++){out[h]+=BigInt(k-1)*v[h];out[h+1]+=v[h]}P.push(out)}let m=1n;for(let u=2*k+5;u<=17;u+=2)m*=BigInt(u);J[k]=2n**BigInt(k)*D**BigInt(7-k)*m}
 function sqrt(n){if(n<2n)return n;let v=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let h=(v+n/v)/2n;if(h>=v)return v;v=h}}
 let hist=Array(17).fill(0),memo=new Map();
 function rt(x){if(!memo.has(x))memo.set(x,sqrt(x*S*S));return memo.get(x)}
 function box(l,r,depth){let a=Array(7).fill(0n);
 for(let i=0;i<7;i++){let c=BigInt(7-2*i)*D/2n;if(c<=l)continue;let X=c-r,Y=c-l,lo=rt(X),hi=rt(Y)+1n;
 for(let k=1;k<=7;k++){lo*=X;hi*=Y;let L=2n*BigInt(k)*l+3n*c,R=2n*BigInt(k)*r+3n*c;
 let q=W[i]>0n?(L>=0n?lo:hi)*L:(R>=0n?hi:lo)*R,w=W[i]*E[7-k]*J[k]*q;for(let h=0;h<k;h++)a[h]+=w*P[k-1][h]}}
 if(a.every(x=>x>0n)){hist[depth]++;return}if(r-l<=1n)throw Error('sign unresolved');let m=(l+r)/2n;box(l,m,depth+1);box(m,r,depth+1)}
 for(let i=0;i<6;i++){let l=BigInt(2*i-7)*D/2n;box(l,l+D,0)}
 return hist
}
console.log(qcert());
