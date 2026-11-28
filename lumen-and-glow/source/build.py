import sys,re,base64,importlib
sys.path.insert(0,'.')
import room
t=open('template3.html').read()
s=t.index('<div class="chips" role="group" aria-label="Lighting style">'); e=t.index('<p class="hint">')
t=t[:s]+'''<p class="ctl">Time of day</p>
    <div class="chips" role="group" aria-label="Time of day">
      <button class="chip" data-t="day" aria-pressed="false">Day</button>
      <button class="chip" data-t="eve" aria-pressed="true">Evening</button>
      <button class="chip" data-t="night" aria-pressed="false">Night</button>
    </div>
    <p class="ctl">Lighting style</p>
    <div class="chips" role="group" aria-label="Lighting style">
      <button class="chip" data-m="warm" aria-pressed="true">Warm and cosy</button>
      <button class="chip" data-m="bright" aria-pressed="false">Bright and modern</button>
      <button class="chip" data-m="statement" aria-pressed="false">Statement</button>
    </div>
    '''+t[e:]
s=t.index('<div class="room" id="room">'); e=t.index('<div class="divider">')
t=t[:s]+'<div class="room" id="room" data-t="eve">\n      '+room.BEFORE+'\n      '+room.AFTER+'\n      '+t[e:]
t=t.replace('<span class="tag l">Before</span><span class="tag r">After</span>','<span class="tag l">Lights off</span><span class="tag r">New lighting</span>')
t=t.replace("This is what we do with your photo. Choose a style, then drag across the room.","This is what we do with your photo. Pick a time of day and a style, then drag across the room to switch the new lighting on.")
t=t.replace('<h2>Pick a mood. Switch it on.</h2>','<h2>Day or night. Switch it on.</h2>')
t=t.replace('.mood{opacity:0;transition:opacity .6s}.mood.show{opacity:1}','''.mood{opacity:0;transition:opacity .6s}.mood.show{opacity:1}
.room svg{isolation:isolate}
.t{opacity:0;transition:opacity .8s}
.room[data-t=day] .t-day,.room[data-t=eve] .t-eve,.room[data-t=night] .t-night{opacity:1}
.lights{transition:opacity .8s}.room[data-t=day] .lights{opacity:.5}.room[data-t=eve] .lights{opacity:.88}
.ctl{font-size:13px;font-weight:600;color:var(--muted);margin:22px 0 -14px}''')
t=t.replace('__SCENE__',room.DEFS).replace('__CARD1__',room.CARD1).replace('__CARD2__',room.CARD2).replace('__CARD3__',room.CARD3)
t=t.replace('We can also suggest lighting for you. Choose a style, then drag across the room to switch it on.','We can also suggest lighting for you. Pick a time of day and a style, then drag across the room to switch it on.')
old=t[t.index("  for(const b of document.querySelectorAll('.chip')){"):t.index("  set(50);")]
t=t.replace(old,'''  for(const b of document.querySelectorAll('.chip[data-m]')){
    b.addEventListener('click',()=>{
      for(const c of document.querySelectorAll('.chip[data-m]'))c.setAttribute('aria-pressed',c===b);
      for(const m of document.querySelectorAll('.mood'))m.classList.toggle('show',m.dataset.m===b.dataset.m);
      if(+cut.value>70)set(35);
    });
  }
  for(const b of document.querySelectorAll('.chip[data-t]')){
    b.addEventListener('click',()=>{
      for(const c of document.querySelectorAll('.chip[data-t]'))c.setAttribute('aria-pressed',c===b);
      room.dataset.t=b.dataset.t;
    });
  }
''')
open('template4.html','w').write(t)
b=lambda q:'data:image/png;base64,'+base64.b64encode(open(q,'rb').read()).decode()
open('index.html','w').write(t.replace('__LOGO__',b('logo-light-t.png')).replace('__FAV__',b('favicon.png')))
for tt in ('day','eve','night'):
  for m in ('warm','bright','statement'):
    x=t.replace('data-t="eve">','data-t="%s">'%tt,1).replace('class="mood show" data-m="warm"','class="mood" data-m="warm"').replace('class="mood" data-m="%s"'%m,'class="mood show" data-m="%s"'%m)
    x=re.sub(r'<script>\n\{.*?</script>','',x,flags=re.S).replace('<div class="room" id="room"','<div class="room" id="room" style="--cut:25%"').replace('__LOGO__','').replace('__FAV__','')
    open('/tmp/t_%s_%s.html'%(tt,m),'w').write(x)
