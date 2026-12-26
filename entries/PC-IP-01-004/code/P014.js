function polycheck(){
 const plus=(a,b,c=1n)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+c*(b[i]||0n)),mul=(a,b)=>{let p=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)p[i+j]+=a[i]*b[j];return p},pow=(a,n)=>{let p=[1n];while(n-->0)p=mul(p,a);return p};
 let Q=plus(mul([27n],mul(pow([3n,9n,4n],2),pow([1n,-1n],4))),mul([1n,1n],pow([3n,0n,-2n],5)),-1n);
 let w=[0n];for(let i=0;i<Q.length;i++)w=plus(w,mul([...Array(i).fill(0n),Q[i]],pow([3n,3n],11-i)));return w.map(String)}
console.log(polycheck());
function iroot(n,h){if(n<2n)return n;let p=BigInt(h),x=1n<<BigInt(Math.ceil(n.toString(2).length/h));for(;;){let y=((p-1n)*x+n/x**(p-1n))/p;if(y>=x)return x;x=y}}
function signWeight(l,q,n=1){
 const h=q-1,bits=h*Math.ceil(((h+3)*l+180)/h),scaled=1n<<BigInt(q*bits),lc=[1n],lo=[],C=[],hi=[];for(let i=0;i<l;i++)lc.push(lc[i]*BigInt(l-i)/BigInt(i+1));let c=1n;
 for(let k=0;k<=l+n;k++){C[k]=c;lo[k]=iroot(BigInt(l+k)*scaled,q)*c;hi[k]=lo[k]+c;c=c*BigInt(l+k)/BigInt(k+1)}
 let v=0n,W=0n;for(let k=n;k<=n+l;k++){let a=0n,b=0n;for(let i=0;i<=Math.min(l,k);i++){let d=lc[i],j=k-i;if(i%2){a-=d*hi[j];b-=d*lo[j]}else{a+=d*lo[j];b+=d*hi[j]}}if(a<0n)throw Error('more bits');let f=iroot(a,h),g=iroot(b,h)+1n,d=lc[k-n];if((k-n)%2){v-=d*g;W-=d*f}else{v+=d*f;W+=d*g}}
 return [l,q,v>0n?1:W<0n?-1:0,Number((W*1000000000000n)/(1n<<BigInt(bits/h)))/1e12]}

console.log([16,32,64,128,256].map(l=>signWeight(l,3)));
