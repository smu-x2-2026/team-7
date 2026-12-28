function map(from){
  clearInterval(timer);P=null;view="map";const c=cur(),all=c>=STG.length,X9=[28,71,33,68,26,73],GP=innerHeight<700?118:128,Y=[],Z=[];let y=150;
  for(let i=STG.length-1;i>=0;i--){Y[i]=y;y+=GP;if(!i||STG[i-1].w!==STG[i].w){Z[STG[i].w]=y+6;y+=76}}
  const x=i=>STG[i].fin?50:X9[i%6],sb=svBest(),dots=STG.slice(0,-1).map(s=>{const a=s.i,b=a+1;return done(a)?[1,2,3,4,5].map(k=>{const t=k/6;return`<i style="left:${x(a)+(x(b)-x(a))*t}%;top:${Y[a]+(Y[b]-Y[a])*t-Math.sin(t*Math.PI)*34-6}px"></i>`}).join(""):""}).join("");
  app.innerHTML=`<div class="scr mp"><div class="sky" aria-hidden="true"><i class="str"></i><i class="mo"></i><i class="hl"></i></div>
  <header class="nh"><div class="hud"><span aria-label="모은 별">${star(18,0)}${STG.reduce((a,s)=>a+(A.st[s.i]||0),0)}</span><span>도감 ${cards()}/${STG.length}</span></div><h1 class="lg"><b>바디</b><i>101</i></h1></header>
  <div class="trk" style="height:${y+30}px"><div class="dts" aria-hidden="true">${dots}</div>
  <button class="nd sv0" id="svb" style="left:50%;top:22px" aria-label="101 서바이벌 도전"><div class="bl">101</div><em></em><span>101 서바이벌${sb?`, 최고 ${sb.n}문제`:""}</span></button>
  ${WORLD.map((w,wi)=>{const L=STG.filter(s=>s.w===wi);return`<h2 class="zs" style="top:${Z[wi]}px"><span>${w.n}</span><small>${L.filter(s=>done(s.i)).length}/${L.length}</small></h2>`}).join("")}
  ${STG.map(s=>{const ok=done(s.i),op=open(s.i);return`<button class="nd ${ok?"dn":op?"cur":"lk"} ${s.fin?"fin":""}" data-st="${s.i}" style="left:${x(s.i)}%;top:${Y[s.i]}px" aria-label="${no(s.i)}단계 ${s.n}${ok?", 완료":op?"":", 잠김"}">${ok?`<div class="s3">${mini3(A.st[s.i],18)}</div>`:""}<div class="bl">${no(s.i)}</div><em></em><span>${s.n}</span>${op&&!ok?`<i class="aw" aria-hidden="true"><svg viewBox="0 0 12 11" shape-rendering="crispEdges"><path fill="#0E1030" d="M4 0h4v1h-4zM3 1h1v1h-1zM8 1h1v1h-1zM3 2h1v1h-1zM8 2h1v1h-1zM3 3h1v1h-1zM8 3h1v1h-1zM1 4h3v1h-3zM8 4h3v1h-3zM0 5h1v1h-1zM11 5h1v1h-1zM1 6h1v1h-1zM10 6h1v1h-1zM2 7h1v1h-1zM9 7h1v1h-1zM3 8h1v1h-1zM8 8h1v1h-1zM4 9h1v1h-1zM7 9h1v1h-1zM5 10h2v1h-2z"/><path fill="#FFFFFF" d="M4 1h2v1h-2zM4 2h2v1h-2zM4 3h2v1h-2zM4 4h2v1h-2zM1 5h5v1h-5zM2 6h4v1h-4zM3 7h3v1h-3zM4 8h2v1h-2zM5 9h1v1h-1z"/><path fill="#7CCBFF" d="M6 1h2v1h-2zM6 2h2v1h-2zM6 3h2v1h-2zM6 4h2v1h-2zM6 5h5v1h-5zM6 6h4v1h-4zM6 7h3v1h-3zM6 8h2v1h-2zM6 9h1v1h-1z"/></svg></i>`:""}</button>`}).join("")}</div>${SRC}
  <div class="dock"><h2>${all?"모든 단계를 다 깼어요!":STG[c].n}</h2><button class="b main go" id="st0">${all?"101 서바이벌 도전":`${no(c)}단계 시작`}</button>${tabs("map")}</div></div>`;
  app.querySelectorAll("[data-st]").forEach(b=>b.onclick=()=>{const i=+b.dataset.st;if(open(i))return overview(i);b.classList.remove("no");void b.offsetWidth;b.classList.add("no");toast("앞 단계를 먼저 깨 주세요!")});
  $("svb").onclick=survive;$("st0").onclick=()=>all?survive():overview(c);
  const at=i=>app.querySelector(`[data-st="${i}"]`),goal=at(Math.min(c,STG.length-1)),hp=document.createElement("div"),bot=()=>app.querySelector(".dock").offsetHeight;
  hp.className="hop";const pn=petNow();hp.innerHTML=buddy("happy")+(pn>=0?petArt(pn,2):"");if(pn>=0)app.querySelector(".mp").classList.add("haspet");app.querySelector(".trk").append(hp);
  const put=n=>{hp.style.left=n.style.left;hp.style.top=n.style.top},see=(n,sm)=>{const r=n.getBoundingClientRect();scrollTo({top:scrollY+r.top-(innerHeight-bot())*.52,behavior:sm?"smooth":"auto"})};
  if(from!=null&&from<c&&at(from)&&!still.matches){const a=at(from);put(a);see(a);hp.style.animation="none"; // 깬 섬에서 다음 섬으로 통통 튀어 감
    const w=app.clientWidth/100,dx=(parseFloat(goal.style.left)-parseFloat(a.style.left))*w,dy=parseFloat(goal.style.top)-parseFloat(a.style.top);
    setTimeout(()=>{if(!hp.isConnected)return;const K=[];for(let i=0;i<=24;i++){const u=i/24;K.push({transform:`translate(${Math.round(dx*u/2)*2}px,${Math.round((dy*u-Math.sin(Math.PI*u)*86)/2)*2}px)`})}see(goal,1);tone(440,.12);tone(660,.14,.1);
      hp.animate(K,{duration:850,easing:"cubic-bezier(.3,.1,.6,1)",fill:"forwards"}).onfinish=e=>{if(!hp.isConnected)return;e.target.cancel();hp.style.animation="";put(goal)}},450)}
  else{put(goal);see(goal)}
  save()}
