# 사용법: python3 src/build_pwa.py [--ios]
# src/index.html(원본) -> 저장소 루트 index.html + version.json (+ --ios: ios/www/index.html)
# 빌드할 때마다 src/build_no.txt 가 1씩 올라가고, 앱 설정 맨 아래의 버전 표시(v1.0.N)가 바뀝니다.
import sys,time
VER=str(int(time.time()))
import os,datetime
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
NF=os.path.join(HERE,'build_no.txt')
N=int(open(NF).read())+1 if os.path.exists(NF) else 1
open(NF,'w').write(str(N))
KST=datetime.timezone(datetime.timedelta(hours=9))
APPV='v1.0.%d · %s'%(N,datetime.datetime.now(KST).strftime('%m/%d %H:%M'))
SRC=os.path.join(HERE,'index.html')
src=open(SRC).read().replace('__APP_VER__',APPV)
head='''<head>
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="목표 상기">
<meta name="apple-mobile-web-app-status-bar-style" content="default">'''
hint=r'''<style>
#ih{position:fixed;left:0;right:0;bottom:0;z-index:9999;display:flex;justify-content:center;padding:0 12px calc(10px + env(safe-area-inset-bottom));pointer-events:none;animation:ihin .35s ease-out}
#ih .c{pointer-events:auto;width:100%;max-width:406px;background:var(--surface,#FFFDF7);color:var(--ink,#1d2420);border:1.5px solid var(--accent,#2E6B4F);border-radius:20px;box-shadow:0 8px 28px rgba(0,0,0,.22);padding:16px 16px 12px;font-family:var(--sans,sans-serif)}
#ih h2{margin:0 0 6px;font-size:18px;font-weight:800;font-family:var(--serif,serif)}
#ih .sc{max-height:52vh;overflow-y:auto;-webkit-overflow-scrolling:touch}#ih h3{margin:8px 0 4px;font-size:15px;color:var(--accentText,#2E6B4F)}#ih .f{font-size:14px;color:var(--ink2,#555);margin:0 0 6px}#ih ol{margin:0 0 10px;padding-left:22px;font-size:16px;line-height:1.55}
#ih li b{color:var(--accentText,#2E6B4F)}
#ih p{margin:0 0 10px;font-size:16px;line-height:1.5}
#ih .r{display:flex;align-items:center;justify-content:space-between;gap:10px}
#ih button{min-height:44px;min-width:44px;padding:0 16px;border-radius:12px;border:1.5px solid var(--line,#ccc);background:var(--surface2,#eee);color:inherit;font:inherit;font-size:15px;font-weight:700}
#ih button.p{background:var(--accent,#2E6B4F);color:var(--onAccent,#fff);border-color:var(--accent,#2E6B4F)}
#ih .ar{text-align:center;font-size:26px;line-height:1;color:var(--accent,#2E6B4F);animation:ihb 1s ease-in-out infinite}
@keyframes ihin{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}
@keyframes ihb{50%{transform:translateY(6px)}}
@media (prefers-reduced-motion:reduce){#ih,#ih .ar{animation:none}}
</style>
<script>
(function(){
  try{
    var ua=navigator.userAgent||'',ios=/iPhone|iPad|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
    if(!ios)return;
    if(navigator.standalone===true||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches))return;
    if(localStorage.getItem('goalremind.ih')==='1')return;
    var other=/CriOS|FxiOS|EdgiOS|NAVER|DaumApps|KAKAOTALK|Line\/|Instagram|FBAN|FBAV/i.test(ua);
    var L={
      ko:{t:'홈 화면에 추가해서 앱처럼 쓰세요',g1:'1단계 · Safari로 열기',g2:'홈 화면에 추가하기',
        o:['오른쪽 아래의 <b>내보내기 버튼</b>(네모 위로 화살표 ↑ 또는 ⋯)을 누르세요','목록에서 <b>Safari로 열기</b>를 누르세요. Safari가 열리면 이 안내가 다시 나와요'],
        s:['화면 맨 아래 가운데의 <b>공유 버튼</b>(네모 위로 화살표 ↑)을 누르세요. 안 보이면 오른쪽 아래 <b>⋯</b>를 누르고 <b>공유</b>를 고르세요','열린 메뉴를 <b>위로 밀어 올려</b> 목록에서 <b>홈 화면에 추가</b>(＋ 네모 아이콘)를 누르세요','이름이 <b>목표 상기</b>인지 확인하고 오른쪽 위 <b>추가</b>를 누르세요','홈 화면에 생긴 <b>초록 과녁 아이콘</b>을 눌러 실행하세요. 앞으로는 이 아이콘으로만 여세요'],
        f:'내보내기 버튼이 안 보이면 주소를 복사해 Safari에 붙여 넣으세요.',c:'닫기',n:'다시 보지 않기',u:'주소 복사',d:'복사했어요'},
      en:{t:'Add to Home Screen to use it like an app',g1:'Step 1 · Open in Safari',g2:'Add to Home Screen',
        o:['Tap the <b>Share button</b> (square with ↑, or ⋯) at the bottom right','Tap <b>Open in Safari</b>. This guide appears again once Safari opens'],
        s:['Tap the <b>Share button</b> (square with ↑) at the bottom center. If you can\'t see it, tap <b>⋯</b> at the bottom right and choose <b>Share</b>','Swipe the menu <b>up</b> and tap <b>Add to Home Screen</b> (square with +)','Check the name is <b>목표 상기</b> and tap <b>Add</b> at the top right','Tap the new <b>green target icon</b> on your Home Screen to launch. Always open the app from this icon'],
        f:'If you can\'t find the button, copy the address and paste it into Safari.',c:'Close',n:'Don\'t show again',u:'Copy address',d:'Copied'},
      ja:{t:'ホーム画面に追加してアプリのように使おう',g1:'ステップ1 · Safariで開く',g2:'ホーム画面に追加する',
        o:['右下の<b>共有ボタン</b>（□に↑、または⋯）をタップ','<b>Safariで開く</b>をタップ。Safariが開くとこの案内が再び表示されます'],
        s:['画面下中央の<b>共有ボタン</b>（□に↑）をタップ。見当たらない場合は右下の<b>⋯</b>から<b>共有</b>を選択','メニューを<b>上にスワイプ</b>して<b>ホーム画面に追加</b>（＋の四角）をタップ','名前が<b>목표 상기</b>であることを確認し、右上の<b>追加</b>をタップ','ホーム画面にできた<b>緑の的アイコン</b>をタップして起動。今後はこのアイコンから開いてください'],
        f:'見つからない場合は、アドレスをコピーしてSafariに貼り付けてください。',c:'閉じる',n:'今後表示しない',u:'アドレスをコピー',d:'コピーしました'},
      zh:{t:'添加到主屏幕，像App一样使用',g1:'第1步 · 用 Safari 打开',g2:'添加到主屏幕',
        o:['点按右下角的<b>分享按钮</b>（方框加↑，或⋯）','点按<b>在 Safari 中打开</b>。Safari 打开后会再次显示本指南'],
        s:['点按屏幕底部中间的<b>分享按钮</b>（方框加↑）。看不到时，点按右下角<b>⋯</b>并选择<b>分享</b>','将菜单<b>向上滑动</b>，点按<b>添加到主屏幕</b>（带＋的方框）','确认名称为<b>목표 상기</b>，点按右上角<b>添加</b>','点按主屏幕上新出现的<b>绿色靶心图标</b>启动。以后请始终从该图标打开'],
        f:'找不到时，请复制地址并粘贴到 Safari。',c:'关闭',n:'不再显示',u:'复制地址',d:'已复制'}};
    var lg='ko';try{var s=JSON.parse(localStorage.getItem('goalremind.v1')||'null');lg=(s&&s.lang)||((navigator.language||'ko').slice(0,2))}catch(e){}
    if(!L[lg])lg='ko';var T=L[lg];
    function show(){
      var d=document.createElement('div');d.id='ih';d.setAttribute('role','dialog');d.setAttribute('aria-label',T.t);
      function ol(a,st){return'<ol start="'+st+'">'+a.map(function(x){return'<li>'+x+'</li>'}).join('')+'</ol>'}
      var h='<div class="c"><h2>'+T.t+'</h2><div class="sc">';
      if(other)h+='<h3>'+T.g1+'</h3>'+ol(T.o,1)+'<p class="f">'+T.f+'</p><h3>'+T.g2+'</h3>'+ol(T.s,3);
      else h+=ol(T.s,1);
      h+='</div><div class="ar" aria-hidden="true">▼</div><div class="r">'+(other?'<button id="ihu">'+T.u+'</button>':'<button id="ihn">'+T.n+'</button>')+'<button class="p" id="ihc">'+T.c+'</button></div>';
      d.innerHTML=h+'</div>';document.body.appendChild(d);
      function rm(){d.remove()}
      document.getElementById('ihc').onclick=rm;
      var n=document.getElementById('ihn');if(n)n.onclick=function(){try{localStorage.setItem('goalremind.ih','1')}catch(e){}rm()};
      var u=document.getElementById('ihu');if(u)u.onclick=function(){var b=u;function ok(){b.textContent=T.d}
        try{navigator.clipboard.writeText(location.href).then(ok,ok)}catch(e){ok()}};
    }
    setTimeout(show,1200);
  }catch(e){}
})();
</script>
'''
s=src.replace('<head>',head,1)
UPD='''<script>
(function(){var V="@@V@@";try{
  fetch('version.json?'+Date.now(),{cache:'no-store'}).then(function(r){return r.json()}).then(function(j){
    if(j&&j.v&&j.v!==V&&!sessionStorage.getItem('goalremind.rl'+j.v)){sessionStorage.setItem('goalremind.rl'+j.v,'1');location.replace(location.pathname+'?v='+j.v)}
  }).catch(function(){})}catch(e){}})();
</script>
'''.replace('@@V@@',VER)
s=s.replace('</body>',UPD+"<script>if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js').catch(()=>{})</script>\n"+hint+"</body>",1)
open(os.path.join(ROOT,'index.html'),'w').write(s)
open(os.path.join(ROOT,'version.json'),'w').write('{"v":"'+VER+'"}')
print('built',APPV)

if '--ios' in sys.argv:
    # 네이티브(Capacitor) 알림 연결을 끼운 아이폰 앱용 본체
    n=src
    old_perm="  permission(){try{return 'Notification' in window?Notification.permission:'unsupported'}catch(e){return 'unsupported'}},\n  async request(){try{if('Notification' in window)await Notification.requestPermission()}catch(e){}},"
    new_perm="""  permission(){if(NLN)return this._np||'default';try{return 'Notification' in window?Notification.permission:'unsupported'}catch(e){return 'unsupported'}},
  async request(){if(NLN){try{const r=await NLN.requestPermissions();this._np=r.display==='granted'?'granted':r.display==='denied'?'denied':'default';this.schedule(this.plan||[])}catch(e){}return}try{if('Notification' in window)await Notification.requestPermission()}catch(e){}},"""
    old_sched="  schedule(plan){this.plan=plan},"
    new_sched="  schedule(plan){this.plan=plan;if(NLN){clearTimeout(this._st);this._st=setTimeout(()=>nativeSchedule(plan),400)}},"
    native="""/* ===== 앱 포장(Capacitor) 네이티브 알림 ===== */
const NLN=(window.Capacitor&&Capacitor.isNativePlatform&&Capacitor.isNativePlatform()&&Capacitor.Plugins&&Capacitor.Plugins.LocalNotifications)||null;
async function nativeSchedule(plan){
  try{
    const st=await NLN.checkPermissions();Notifier._np=st.display==='granted'?'granted':st.display==='denied'?'denied':'default';
    if(Notifier._np!=='granted')return;
    const pend=await NLN.getPending();if(pend.notifications.length)await NLN.cancel({notifications:pend.notifications});
    if(!S.master||paused())return;
    const now=Date.now(),list=[];
    for(const e of plan){if(e.t<=now+5000)continue;const m=buildMessage(e);if(!m)continue;
      list.push({id:list.length+1,title:m.title,body:m.body,schedule:{at:new Date(e.t),allowWhileIdle:true},actionTypeId:'GOAL',extra:{goalId:m.goalId}});
      if(list.length>=60)break}
    if(list.length)await NLN.schedule({notifications:list});
  }catch(e){}
}
if(NLN){
  try{NLN.registerActionTypes({types:[{id:'GOAL',actions:[{id:'done',title:'했어요'},{id:'snooze',title:'1시간 뒤'}]}]})}catch(e){}
  NLN.addListener('localNotificationActionPerformed',ev=>{
    const id=ev.notification&&ev.notification.extra&&ev.notification.extra.goalId;
    if(ev.actionId==='done'||ev.actionId==='snooze')goalAct(ev.actionId,id);
    else if(id){ui.stack=[id];ui.tab='home'}
    save();render()});
}
"""
    marker="/* ===== 어댑터: 알림"
    for o in (old_perm,old_sched,marker):
        assert o in n,'ios patch anchor missing: '+o[:40]
    n=n.replace(old_perm,new_perm).replace(old_sched,new_sched).replace(marker,native+marker,1)
    os.makedirs(os.path.join(ROOT,'ios','www'),exist_ok=True)
    open(os.path.join(ROOT,'ios','www','index.html'),'w').write(n)
    print('built ios/www/index.html')
