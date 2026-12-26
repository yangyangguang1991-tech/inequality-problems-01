const M=359,k=14,Q=16385n,B=4*M+180,S=1n<<BigInt(B),I=BigInt;
function at(N,D){let t=S*N/D,w=t*t/S,h=0n,j=1n;while(t){h+=t/j;t=t*w/S;j+=2n}return 2n*h}
function isq(n){if(n<2n)return n;let x=1n<<I(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x){if(x*x>n||(x+1n)*(x+1n)<=n)throw Error('root');return x}x=y}}
const T=Array.from({length:17},(_,i)=>at(I(i),I(i+32)));
let v=[],e0=0n;for(let m=1;m<=2*M+1;m++){let u=I(m),h=u.toString(2).length-1,P=1n<<I(h),j=16n*u/P;let lg=I(h)*T[16]+T[Number(j)-16]+at(16n*u-j*P,16n*u+j*P),d=I(h+2)*I(6*B+10),x=lg/Q,t=S,a=S,i=0n;do{i++;t=t*x/(S*i);a+=t}while(t);v.push(a);let e=4n*(d/Q+2n)+3n*(i+1n);if(e>e0)e0=e}
for(let i=0;i+1<v.length;i++)v[i]=v[i+1]-v[i];v.pop();
let npos=0,fac=1n;for(let l=1;l<=M;l++){let b=1n;for(let j=1;j<l;j++)b=b*I(2*l+1-j)/I(j);let E=(b*e0)<<I(l),B2=l+115,S2=1n<<I(B2),shift=I(B-B2),c=1n,lo=0n,hi=0n;for(let i=0;i<=l;i++){let u=(v[i]-E)>>shift,w=((v[i]+E)>>shift)+1n;if(u<=0n)throw Error('precision');for(let j=0;j<k;j++){u=isq(u*S2);w=isq(w*S2)+1n}lo+=(i%2?-w:u)*c;hi+=(i%2?-u:w)*c;if(i<l)c=c*I(l-i)/I(i+1)}let a=lo*10n**23n/S2,bb=hi*10n**23n/S2;if(l<359){if(100n*a*Q*I(l+1)**I(l)<=101n*10n**23n*fac)throw Error('comparison');npos++}else if(!(lo*10n**23n > -591744463575n*S2 && hi*10n**23n < -591744463574n*S2))throw Error('interval');if(l>=356)console.log(l,String(a),String(bb));fac*=I(l);if(l<M){for(let i=0;i+1<v.length;i++){let m=i+1,t=I(m+1)*v[i+1]+I(l-m)*v[i];if(t%I(l))throw Error('recurrence');v[i]=t/I(l)}v.pop()}}
console.log('certified improvements',npos);
