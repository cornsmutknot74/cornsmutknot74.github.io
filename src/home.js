// ---- the free apps take turns
{const S=[...document.querySelectorAll('.sl')],D=[...document.querySelectorAll('.dot')],b=$('pause');let k=0,play=!calm;
 const show=i=>{k=i;S.forEach((e,j)=>e.classList.toggle('on',j===i));D.forEach((e,j)=>e.setAttribute('aria-pressed',j===i))};
 const label=()=>{b.textContent=play?'Pause':'Play'};label();
 D.forEach((e,i)=>e.onclick=()=>{play=false;label();show(i)});b.onclick=()=>{play=!play;label()};
 setInterval(()=>{if(play&&!document.hidden)show((k+1)%S.length)},7000)}
// ---- scrolling: panels slide in and settle, and the hills drift apart. With Reduce Motion on, the panels still stack but nothing else moves
if(!calm){const P=[...document.querySelectorAll('.panel')],after=document.querySelector('.house'),L=[...document.querySelectorAll('#valley [data-s]')];let due=false;const c=x=>Math.max(0,Math.min(1,x));
 const run=()=>{due=false;const H=innerHeight,T=P.map(p=>p.getBoundingClientRect().top);T.push(after.getBoundingClientRect().top);
  P.forEach((p,i)=>{const e=c(1-T[i]/H);p.style.setProperty('--p',1-(1-e)*(1-e));p.style.setProperty('--q',c(1-T[i+1]/H))});
  if(scrollY<H)L.forEach(l=>{l.style.transform=`translateY(${scrollY*l.dataset.s}px)`})};
 const ask=()=>{if(!due){due=true;requestAnimationFrame(run)}};addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);run()}
// ---- if you are reading this you have already found the goat: three taps on the title
function bleat(c,to,vol){const s=c.currentTime+.04,d=1.05+Math.random()*.3,k=.94+Math.random()*.14,G=v=>{const g=c.createGain();g.gain.value=v;return g};
 const o=c.createOscillator(),f=o.frequency;o.type='sawtooth';f.setValueAtTime(300*k,s);f.linearRampToValueAtTime(455*k,s+.13);f.linearRampToValueAtTime(410*k,s+d*.7);f.linearRampToValueAtTime(290*k,s+d);
 const v=c.createOscillator(),vf=G(34),va=G(.46),am=G(.54);v.frequency.setValueAtTime(7.5,s);v.frequency.linearRampToValueAtTime(10.5,s+d);v.connect(vf);vf.connect(f);v.connect(va);va.connect(am.gain);
 const mix=G(1);for(const[hz,q,g]of[[680,2.2,1],[1750,4,1.5],[2650,5,1.1],[3600,5,.5]]){const b=c.createBiquadFilter(),h=G(g);b.type='bandpass';b.frequency.setValueAtTime(hz*.55,s);b.frequency.linearRampToValueAtTime(hz,s+.16);b.Q.value=q;o.connect(b);b.connect(h);h.connect(mix)}
 const sh=c.createWaveShaper(),N=257,cu=new Float32Array(N);for(let i=0;i<N;i++)cu[i]=Math.tanh(3.2*(i/(N-1)*2-1));sh.curve=cu;
 const env=G(0),e=env.gain;e.setValueAtTime(0,s);e.linearRampToValueAtTime(vol*.35,s+.05);e.linearRampToValueAtTime(vol,s+.16);e.setValueAtTime(vol,s+d*.72);e.linearRampToValueAtTime(0,s+d);
 mix.connect(am);am.connect(sh);sh.connect(env);env.connect(to);o.start(s);v.start(s);o.stop(s+d);v.stop(s+d)}
{const goat=$('goat'),meh=$('meh'),svg=$('valley'),ridge=$('ridge');let n=0,t=0,hush=0,ac=null,out=false;const len=ridge.getTotalLength();
 const speak=vol=>{if(ac)bleat(ac,ac.destination,vol);if(vol<.5)return;meh.style.display='';goat.classList.remove('walk');clearTimeout(hush);hush=setTimeout(()=>{meh.style.display='none';goat.classList.add('walk')},1700)};
 const put=l=>{const p=ridge.getPointAtLength(l),a=ridge.getPointAtLength(Math.max(0,l-8)),b=ridge.getPointAtLength(Math.min(len,l+8));goat.setAttribute('transform',`translate(${p.x} ${p.y+2}) rotate(${Math.atan2(b.y-a.y,b.x-a.x)*46}) translate(-42 -66)`);return p.x};
 const at=x=>{let a=0,b=len;for(let i=0;i<24;i++){const m=(a+b)/2;if(ridge.getPointAtLength(m).x<x)a=m;else b=m}return a};
 goat.onclick=()=>speak(.8);
 $('title').onclick=()=>{if(out){speak(.8);return}clearTimeout(t);t=setTimeout(()=>{n=0},2000);if(++n<3)return;n=0;
  try{ac=ac||new AudioContext();ac.resume()}catch(e){}
  out=true;goat.style.display='';goat.classList.add('walk');
  if(calm){put(at(800));speak(.8);setTimeout(()=>{goat.style.display='none';out=false},3800);return}
  const half=svg.clientWidth/2/Math.max(svg.clientWidth/1600,svg.clientHeight/520),x0=Math.max(0,800-half-50),x1=Math.min(1600,800+half+50);
  let l=at(x0),last=0,hold=0,said=false;put(l);speak(.3); // one from far off, then one in person
  const go=now=>{const dt=Math.min(.05,(now-last)/1000||0);last=now;if(hold>0)hold-=dt;else l+=dt*(half<500?85:170);const x=put(l);if(!said&&x>=775){said=true;hold=2.1;speak(.8)}if(x>=x1-1||l>=len){goat.style.display='none';out=false;return}requestAnimationFrame(go)};requestAnimationFrame(go)}}
