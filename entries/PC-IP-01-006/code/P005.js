function iroot(n){if(n<2n)return n;let r=1n<<BigInt(Math.ceil(n.toString(2).length/3));for(;;){let h=(2n*r+n/(r*r))/3n;if(h>=r)return r;r=h}}
function sign(l,x,y){x=BigInt(x);y=BigInt(y);let bits=8*l+80,A=0n,B=0n,C=1n;for(let j=0;j<=l;j++){let k=x+BigInt(j)*y,v=iroot((k<<BigInt(3*bits))/y),P=1n;for(let h=1;h<l;h++)P*=k+BigInt(h)*y;let w=(((l-j)%2)?-1n:1n)*P*C;A+=w*v+(w<0n?w:0n);B+=w*v+(w>0n?w:0n);if(j<l)C=C*BigInt(l-j)/BigInt(j+1)}return A>0n?1:B<0n?-1:0}
function isolate(l,D){let L=0,R=D;if(sign(l,0,D)!==-1||sign(l,D,D)!==1)return null;while(R-L>1){let x=(L+R)>>1,h=sign(l,x,D);if(!h)throw Error('increase precision');if(h<0)L=x;else R=x}return[l,L,R,D]}
console.log([2,4,10,20,48,100,200].map(n=>isolate(n,100000)));
