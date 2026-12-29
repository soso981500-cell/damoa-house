import json
BASE='https://soso981500-cell.github.io/damoa-house/'
PAGES={
'buy':dict(title='매물 구해요',h1='찾는 매물<br>알려 주세요',lab='아파트 · 상가 · 토지',
 desc='군산 아파트 상가 토지 구하시는 분. 몇 가지만 고르면 다모아로 문자가 바로 갑니다.',
 head='[다모아 매물 구해요]',
 qs=[('kind','종류','radio',['아파트','상가','토지','주택']),
     ('deal','거래','radio',['매매','전세','월세']),
     ('area','원하는 동네','text','예) 디오션시티 / 지곡동 / 상관없어요'),
     ('budget','예산','text','예) 3억 / 보증금 3000 월 140'),
     ('when','입주 시기','radio',['바로','3개월 안','6개월 안','협의']),
     ('size','평수 · 업종','text','예) 30평대 / 카페 15평'),
     ('memo','더 하실 말씀','area','예) 초등학교 가까운 곳 / 주차 편한 자리')]),
'sell':dict(title='매물 내놔요',h1='맡기실 매물<br>알려 주세요',lab='아파트 · 상가 · 토지',
 desc='군산 아파트 상가 토지 매물 맡기실 분. 몇 가지만 고르면 다모아로 문자가 바로 갑니다.',
 head='[다모아 매물 내놔요]',
 qs=[('kind','종류','radio',['아파트','상가','토지','주택']),
     ('deal','거래','radio',['매매','전세','월세']),
     ('where','단지 · 위치','text','예) 디오션1차 103동 / 조촌동 234'),
     ('price','희망 가격','text','예) 3억4000 / 보증금 4000 월 140'),
     ('when','입주 가능','radio',['바로','3개월 안','6개월 안','협의']),
     ('memo','더 하실 말씀','area','예) 집 보여주기 편한 시간 / 옵션')])}
CSS=open('/tmp/formcss.css').read()
for k,p in PAGES.items():
    items=''
    for n,l,t,o in p['qs']:
        if t=='radio':
            ch=''.join(f'<label><input type="radio" name="{n}" value="{v}"><span>{v}</span></label>' for v in o)
            items+=f'<fieldset><legend>{l}</legend><div class="ch">{ch}</div></fieldset>'
        elif t=='text':
            items+=f'<fieldset><legend>{l}</legend><input class="tx" name="{n}" placeholder="{o}"></fieldset>'
        else:
            items+=f'<fieldset><legend>{l}</legend><textarea class="tx" name="{n}" rows="3" placeholder="{o}"></textarea></fieldset>'
    labels=json.dumps({n:l for n,l,_,_ in p['qs']},ensure_ascii=False)
    other='sell' if k=='buy' else 'buy'; otherT=PAGES[other]['title']
    html=f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['title']} | 군산다모아하우스</title><meta name="description" content="{p['desc']}">
<meta property="og:type" content="website"><meta property="og:site_name" content="군산다모아하우스"><meta property="og:title" content="{p['title']} | 군산다모아하우스">
<meta property="og:description" content="{p['desc']}"><meta property="og:url" content="{BASE}{k}/"><meta property="og:image" content="{BASE}assets/og.jpg">
<link rel="canonical" href="{BASE}{k}/"><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css"><style>{CSS}</style></head><body>
<header><a class="logo" href="../">다모아하우스<i></i></a><a class="call" href="tel:01064719811">전화 상담</a></header>
<main><p class="lab">{p['lab']}</p><h1>{p['h1']}</h1><p class="sub">몇 개만 고르고 문자 보내기 누르면 끝</p>
<form id="f">{items}</form>
<div class="go"><button id="send" type="button">문자로 보내기</button><button id="copy" type="button" class="o">내용 복사</button>
<p class="pc">PC에서는 내용 복사 후 010-6471-9811로 보내 주세요</p></div>
<a class="sw" href="../{other}/">{otherT} 쪽은 여기 ›</a>
<p class="ft">군산다모아하우스 공인중개사사무소 · 대표 유주희<br>군산시 궁포2로 20 디오션시티푸르지오상가 15호 · 010-6471-9811<br>등록번호 45130-2015-00087<br>보내 주신 내용은 문자로만 오고 홈페이지에 남지 않습니다</p></main>
<script>
const L={labels},H="{p['head']}";
function txt(){{const f=new FormData(document.getElementById('f'));let s=H;for(const [n,l] of Object.entries(L)){{const v=(f.get(n)||'').trim();if(v)s+='\\n'+l+': '+v}}return s}}
document.getElementById('send').onclick=()=>{{const b=encodeURIComponent(txt());const ios=/iPhone|iPad|iPod/.test(navigator.userAgent);location.href='sms:01064719811'+(ios?'&':'?')+'body='+b}};
document.getElementById('copy').onclick=async e=>{{try{{await navigator.clipboard.writeText(txt());e.target.textContent='복사됐어요'}}catch(x){{prompt('아래 내용을 복사해 주세요',txt())}}}};
</script></body></html>'''
    open(f'/home/user/damoa-house/{k}/index.html','w',encoding='utf-8').write(html)
