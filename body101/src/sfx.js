/* 효과음: 파일 없이 브라우저가 바로 만들어 내는 소리. O 음, N 바스락, 시간은 초 */
let SX=null,SO=null;
function sxo(){if(!SX){SX=new AudioContext();const c=SX.createDynamicsCompressor();c.threshold.value=-14;SO=SX.createGain();SO.gain.value=.9;SO.connect(c).connect(SX.destination)}if(SX.state==="suspended")SX.resume();return SX}
const env=(g,t,d,v)=>{g.setValueAtTime(.0001,t);g.linearRampToValueAtTime(v,t+Math.min(.012,d*.2));g.setValueAtTime(v,t+d*.45);g.exponentialRampToValueAtTime(.0001,t+d)};
const crv=(p,a,t,d)=>{a=[].concat(a);p.setValueAtTime(a[0],t);a.slice(1).forEach((f,i)=>p.linearRampToValueAtTime(f,t+d*(i+1)/(a.length-1)))};
function O(f,at,d,v=.1,ty="square",bp,q=3){const x=sxo(),t=x.currentTime+.02+at,o=x.createOscillator(),g=x.createGain();o.type=ty;crv(o.frequency,f,t,d);env(g.gain,t,d,v);let z=o.connect(g);if(bp){const b=x.createBiquadFilter();b.type="bandpass";b.Q.value=q;crv(b.frequency,bp,t,d);z=z.connect(b)}z.connect(SO);o.start(t);o.stop(t+d+.02)}
let NB=null;function N(at,d,v,f,q=1){const x=sxo(),t=x.currentTime+.02+at;if(!NB){NB=x.createBuffer(1,x.sampleRate/2,x.sampleRate);const a=NB.getChannelData(0);for(let i=0;i<a.length;i++)a[i]=Math.random()*2-1}const s=x.createBufferSource(),b=x.createBiquadFilter(),g=x.createGain();s.buffer=NB;s.loop=true;b.type="bandpass";b.Q.value=q;crv(b.frequency,f,t,d);env(g.gain,t,d,v);s.connect(b).connect(g).connect(SO);s.start(t,Math.random()*.3);s.stop(t+d+.02)}
const seq=(L,st,d,v,ty,at=0)=>L.forEach((f,i)=>f&&O(f,at+i*st,d,v,ty));
const bark=(at=0,p=1,v=.5)=>{O([260*p,520*p,190*p],at,.13,v,"sawtooth",[700*p,1300*p,600*p],1.6);N(at,.06,v*.35,1500*p,1.2)},
  meow=(at=0,p=1,d=.55,v=.5)=>{O([480*p,820*p,760*p,430*p],at,d,v,"sawtooth",[800,1900,1500,700],2.4);O([480*p,820*p,760*p,430*p],at,d,v*.16,"triangle")};
/* 아기 고양이: 높고 얇고 짧게. mew 야옹, nyam 냠 */
const mew=(at=0,p=1,d=.3,v=.3)=>{O([820*p,1240*p,1180*p,860*p],at,d,v*.5,"triangle");O([820*p,1240*p,1180*p,860*p],at,d,v,"sawtooth",[1500,3300,2900,1500],3.2)},
  nyam=(at,p=1,v=.26)=>{O([700*p,1080*p,640*p],at,.12,v*.6,"triangle");O([700*p,1080*p,640*p],at,.12,v,"sawtooth",[1000,2900,1100],3.4);N(at+.1,.03,v*.35,[3200,2200],1.4)};
/* 종소리: 치자마자 울리고 길게 사라짐. h는 [배수, 세기, 길이] */
const bl=(f,at,d,v,h=[[1,1,1],[2,.35,.6],[3.01,.18,.35],[5.4,.1,.15]])=>{const x=sxo(),t=x.currentTime+.02+at;h.forEach(([m,a,l])=>{const o=x.createOscillator(),g=x.createGain();o.frequency.value=f*m;g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v*a,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+d*l);o.connect(g).connect(SO);o.start(t);o.stop(t+d*l+.02)})},XY=[[1,1,1],[4,.3,.25],[9.2,.08,.08]];
const crunch=(at,v=.6)=>{N(at,.05,v,[2600,1500],1.1);N(at+.055,.07,v*.75,[1700,900],1)};
const SF={
 eat1:()=>[0,.24,.48].forEach((t,i)=>crunch(t,.7-i*.1)),
 eat2:()=>[0,.22,.44].forEach((t,i)=>O([300,520,240],t,.17,.42,"sawtooth",[500,1500,450],2.6)),
 eat3:()=>{[0,.15,.3].forEach(t=>O([520,180],t,.09,.13));seq([784,1047],.08,.11,.1,"square",.48)},
 win1:()=>{seq([784,988,1175],.17,.42,.2,"triangle");O(1568,.51,.7,.2,"triangle");O(1175,.51,.7,.1,"triangle")},
 win4:()=>{bl(784,0,.5,.32,XY);bl(1047,.16,.5,.32,XY);bl(1319,.32,1,.34,XY)},
 win5:()=>{bl(1047,0,1.1,.2);bl(1319,.2,1.1,.2);bl(1568,.4,1.7,.22);bl(784,.4,1.7,.1)},
 win6:()=>[1047,1319,1568,2093,2637].forEach((f,i)=>bl(f,i*.085,i>3?1.3:.6,.2)),
 win7:()=>{bl(784,0,.5,.28,XY);bl(988,.15,.5,.28,XY);bl(1175,.3,.6,.28,XY);[784,988,1175,1568].forEach(f=>bl(f,.52,1.4,.15))},
 win2:()=>{seq([523,523,523,698,880],.1,.11,.09);O(1047,.5,.45,.1);O(698,.5,.45,.06)},
 win3:()=>{seq([659,784,1047],.1,.18,.14,"triangle");bark(.38,1.15,.5);bark(.54,1.25,.5);meow(.74,1.2,.42,.45)},
 dog1:()=>{bark(0);bark(.2,1.1);seq([523,659,784,1047],.09,.16,.09,"square",.46)},
 dog2:()=>{[0,.13,.3].forEach((t,i)=>bark(t,1.45+i*.1,.45));seq([1047,1319,1568],.08,.2,.12,"triangle",.5)},
 dog3:()=>{seq([392,523,659,784],.12,.13,.09);O(1047,.48,.4,.1);bark(.95,.95,.55);bark(1.15,1.05,.55)},
 cat1:()=>{meow(0,1,.6);seq([659,784,988,1319],.09,.16,.09,"square",.66)},
 cat2:()=>{meow(0,1.4,.26,.42);meow(.32,1.5,.3,.42);seq([1319,1568,2093],.08,.2,.1,"triangle",.68)},
 eat4:()=>[0,.17,.34,.51].forEach((t,i)=>nyam(t,[1,1.08,1,1.15][i])),
 cat4:()=>{seq([392,523,659,784],.12,.13,.09);O(1047,.48,.4,.1);mew(.95,1,.26);mew(1.27,1.12,.36)},
 cat3:()=>{seq([392,523,659,784],.12,.13,.09);O(1047,.48,.4,.1);meow(.95,1.05,.65)},
 /* 라면가게 손님이 맛있다고 내는 소리 */
 vdog:()=>{bark(0,1.4,.5);bark(.17,1.55,.5)},vcat:()=>{mew(0,1,.22);mew(.27,1.14,.34)},vmole:()=>[0,.17].forEach((t,i)=>{O([760+i*120,1320+i*160,1100+i*120],t,.13,.16,"triangle");O([760+i*120,1320+i*160,1100+i*120],t,.13,.14,"sawtooth",[1200,2600,1800],3)}),
 shot:()=>{O([260,90],0,.13,.13);N(0,.08,.35,[1400,500],.9)},
 /* 게임 안 효과음: 모두 빰빠밤(win2)과 같은 네모파 소리로 */
 fan:()=>{seq([523,523,523,698,880],.1,.11,.09);O(1047,.5,.2,.1);seq([880,1047],.12,.12,.09,"square",.72);O(1397,.97,.6,.1);O(1047,.97,.6,.05);O(698,.97,.6,.05);seq([175,175,175,233,262],.1,.09,.12,"triangle");O(175,.97,.5,.14,"triangle")},
 good:()=>seq([988,1319],.07,.12,.08),bad:()=>seq([233,185],.11,.13,.08),pair:()=>seq([784,1047,1319],.06,.1,.08),
 slice:()=>{N(0,.09,.4,[5200,1400],1.2);O([1400,500],.01,.09,.05)},snap:()=>{O(392,0,.04,.09);seq([784,1175],.06,.1,.08,"square",.04)},
 burst:()=>{N(0,.16,.45,[900,3800],.8);seq([659,988,1319,1760],.05,.09,.08,"square",.04)},
 catch:()=>seq([659,988,1319],.05,.09,.08),pop:()=>O([330,660],0,.06,.05),bonk:()=>{O([700,1900],0,.06,.1);O([1700,620],.06,.09,.1);seq([1047,1568],.06,.09,.07,"square",.17)},
 combo:n=>{const f=523*Math.pow(2,Math.min(n,14)/12);seq([f,f*1.26,f*1.5],.045,.08,.06,"square",.06)},guard:()=>{seq([1175,1568,1175,1568],.05,.07,.07);bark(.28,1.2,.45)},
 fail:()=>{seq([494,466,440],.16,.16,.08);O([415,390,415,390,415,370],.48,.5,.08)},tick:()=>O(1047,0,.03,.04),click:()=>O(740,0,.035,.04),flip:()=>seq([523,784],.03,.045,.05),hop:()=>O([330,620],0,.08,.05),pick:()=>O([392,587],0,.06,.06),page:()=>seq([587,784],.04,.05,.05),
 coin:()=>{O(988,0,.07,.08);O(1319,.07,.32,.08)},stamp:()=>{O([220,70],0,.1,.12);N(0,.05,.35,500,.8)},lvl:()=>{seq([523,659,784,1047,784,1047,1319],.075,.1,.08);O(1568,.53,.4,.08);O(1047,.53,.4,.05)},twk:()=>seq([1047,1319,1568,2093,1568,2093,2637],.06,.09,.06)};
