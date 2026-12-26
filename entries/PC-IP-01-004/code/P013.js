function root(n,k){
 if(n<2n)return n;let bits=n.toString(2).length,h=BigInt(k),w=Math.max(0,bits-44),log=Math.log2(Number(n>>BigInt(w)))+w,e=Math.floor(log/k);
 let shift=Math.max(0,e-39),x=BigInt(Math.ceil(2**(log/k-shift))+8)<<BigInt(shift);
 while(x**h<n)x+=1n<<BigInt(shift);for(;;){let y=((h-1n)*x+n/x**(h-1n))/h;if(y>=x){if(x**h>n||(x+1n)**h<=n)throw Error('bad root');return x}x=y}}
function witness(l,B){let q=65,k=64,S=1n<<BigInt(B),SQ=1n<<BigInt(B*q),Z=1n<<BigInt(B*(q-2)),C=1n,v=Array(l-1).fill(0n),M=[];
 for(let j=0;j<=l+1;j++){let m=l+j;v.push(C*root(BigInt(m)*SQ,q));M.push(C);C=C*BigInt(m)/BigInt(j+1)}let E=(1n<<BigInt(l))*M.at(-1);
 for(let j=0;j<l;j++){for(let h=0;h+1<v.length;h++)v[h]=v[h+1]-v[h];v.pop()}
 let a=0n,b=0n,c=1n;for(let j=0;j<=l;j++){if(v[j]<=E)throw Error('precision');let lo=root((v[j]-E)*Z,k),hi=1n+root((v[j]+E)*Z,k);if(j%2){a-=c*hi;b-=c*lo}else{a+=c*lo;b+=c*hi}c=c*BigInt(l-j)/BigInt(j+1)}
 if(l===1300&&!(a*10n**18n > -204275799441n*S && b*10n**18n < -204275799440n*S))throw Error('second interval');if(l===512&&!(a*10n**18n > -26860922602n*S && b*10n**18n < -26860922601n*S))throw Error('claimed open interval');return [l,B,String(a*10n**18n/S),String(b*10n**18n/S),b<0n]}
console.log(witness(512,2148));
// Additional, slower check: console.log(witness(1300,5300));
