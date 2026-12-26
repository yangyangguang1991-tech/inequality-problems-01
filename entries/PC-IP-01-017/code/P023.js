function permutations(values) {
  if (values.length === 0) return [[]];
  return values.flatMap((x,i) =>
    permutations(values.filter((_,j) => j !== i)).map(rest => [x,...rest]));
}
function checkEdges(n) {
  const perms = permutations(Array.from({length:n},(_,i)=>i));
  const masks = perms.map(p => p.reduce((m,col,row) => m | (1 << (n*row+col)),0));
  const vertices = new Set(masks), all = (1 << (n*n))-1;
  const edges = [], swapWeight = n === 3 ? 2 : 1;
  const full = swapWeight*n*(n-1)/2 + n*(n-1)*(n-2)/3;
  for (let i=0;i<masks.length;i++) for (let j=i+1;j<masks.length;j++) {
    const moved = perms[i].filter((v,r) => v !== perms[j][r]).length;
    if (moved===2 || moved===3)
      edges.push([masks[i]&masks[j],all^(masks[i]|masks[j]),moved===2?swapWeight:1]);
  }
  let worst=0;
  for (let u=0;u<=all;u++) {
    let total=0;
    for (const [ones,zeros,weight] of edges)
      if ((u&ones)===ones && (u&zeros)===0) total+=weight;
    if (vertices.has(u)) {if (total!==full) throw Error("vertex weight");}
    else {worst=Math.max(worst,total); if (total>=full) throw Error("nonvertex weight");}
  }
  return [n,edges.length,worst,full];
}
function checkFrustum(d,a,T) {
  const Dnum=d*a, Dden=(d-1)*T+a, counts=[0,0];
  function visit(coords,left) {
    if (coords.length<d) {
      for (let x=0;x<=left;x++) visit([...coords,x],left-x);
      return;
    }
    const sum=T-left;
    if (sum<a) return;
    if (sum*Dden<=T*Dnum) {
      if (sum*Dden<a*Dnum) throw Error("centre copy");
      counts[0]++;
    } else {
      if (!coords.some(x=>d*x*Dden>=T*Dnum) || d*(sum-a)*Dden<(T-a)*Dnum)
        throw Error("vertex copy");
      counts[1]++;
    }
  }
  visit([],T);
  return counts;
}
function checkTriangle(T,p,q) {
  const counts=[0,0];
  for (let x=0;x<=T;x++) for(let y=0;y<=T-x;y++) {
    const a=[x,y,T-x-y].sort((u,v)=>v-u);
    if (2*q*a[1]<=(q-2*p)*T) counts[0]++;
    else {
      if(2*q*a[0]>(q+2*p)*T || q*a[2]>2*p*T) throw Error("negative covering");
      counts[1]++;
    }
  }
  return counts;
}
function checkEnergy() {
  const positions=[0,0,1,1,2,2], list=[];
  function build(a) {
    if(a.length<6) {for(const t of [-1,0,1]) build([...a,t]);return}
    if(a.reduce((s,x)=>s+x,0)===0) list.push(a);
  }
  build([]);
  const moment=x=>x.reduce((s,v,i)=>s+v*positions[i],0);
  const dist=(x,y)=>x.reduce((s,v,i)=>s+v*y.reduce(
    (t,w,j)=>t+w*Math.abs(positions[i]-positions[j]),0),0);
  const pairs=x=>x[0]*x[1]+x[2]*x[3]+x[4]*x[5];
  function slack(p,q,a,b) {
    const norm=[...p,...q].reduce((s,t)=>s+t*t,0);
    const F=dist(p,p)+dist(q,q)-dist(p,q), H=pairs(p)+pairs(q);
    return -6*b*F-6*a*H-Math.min(3*a,4*b-3*a)*norm;
  }
  let count=0;
  for (const p of list) for(const q of list) if(moment(p)===moment(q)) {
    for(const [a,b] of [[1,3],[2,3],[1,1],[4,3],[3,2]])
      if(slack(p,q,a,b)<0) throw Error("coercivity");
    count++;
  }
  const z=Array(6).fill(0), within=[1,-1,0,0,0,0], equal=[1,1,-2,-2,1,1];
  if(slack(within,z,1,3)!==0 || slack(equal,equal,1,1)!==0 ||
     slack(equal,equal,4,3)!==0) throw Error("sharpness");
  return count;
}
const results = {
  edges:[checkEdges(3),checkEdges(4)],
  frusta:[[2,7,24],[3,5,18],[4,6,15]].map(a=>checkFrustum(...a)),
  triangles:[[100,1,20],[120,1,32]].map(a=>checkTriangle(...a)),
  energyPairs:checkEnergy()
};
console.log(results);
