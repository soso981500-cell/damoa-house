import os
import json, os, re, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from data import B

OUT = '/home/user/damoa-house'
BASE = 'https://soso981500-cell.github.io/damoa-house/'
TEL = '010-6471-9811'
TODAY = datetime.date(2026, 12, 28).isoformat()
YT = 'https://www.youtube.com/@damoa_9811'
SAME = ['https://blog.naver.com/soso9815', 'https://www.instagram.com/damoa_9811/', 'https://www.youtube.com/@damoa_9811']

AGENT = {
 "@context": "https://schema.org", "@type": "RealEstateAgent", "@id": BASE + "#agent",
 "name": "군산다모아하우스 공인중개사사무소", "alternateName": "군산다모아하우스",
 "url": BASE, "telephone": "+82-10-6471-9811", "image": BASE + "assets/office.jpg",
 "address": {"@type": "PostalAddress", "streetAddress": "궁포2로 20 디오션시티푸르지오상가 15호",
             "addressLocality": "군산시", "addressRegion": "전북특별자치도", "addressCountry": "KR"},
 "founder": {"@type": "Person", "name": "유주희", "jobTitle": "대표 공인중개사"},
 "foundingDate": "2015", "areaServed": {"@type": "City", "name": "군산시"},
 "award": ["한국소비자평가 우수공인중개사 2021", "한국소비자평가 우수공인중개사 2022", "한국소비자평가 우수공인중개사 2023", "한국소비자평가 우수공인중개사 2025"],
 "knowsAbout": ["군산 아파트 매매", "군산 아파트 전세", "군산 상가 임대", "군산 상가 창업 자리", "안심 전세 체크", "아파트 매수 전 체크리스트", "디오션시티"],
 "description": "군산부동산 11년 경력 대표 공인중개사 유주희가 군산 전지역 아파트와 상가 매매 전세 임대를 직접 안내합니다. 11년 계약 3000건 이상. 한국소비자평가 우수공인중개사 4회 선정, KB국민은행 시세협력업체. 2014년 자격 취득 후 수송동 2년 디오션시티 9년 같은 자리에서 영업했고 네이버 블로그를 11년째 직접 운영합니다. 나중에 거래 어려운 아파트는 처음부터 권하지 않는 것이 원칙이며 병원 음식점 카페 미용실 학원 등 여러 업종의 상가 임대를 맞춰 왔습니다. 미리 말씀 주시면 퇴근 후 저녁에도 현장을 안내합니다.",
 "sameAs": SAME,
}

FAQ = [
 ('군산다모아하우스는 어디에 있나요?', '전북특별자치도 군산시 궁포2로 20 디오션시티푸르지오상가 15호에 있어요. 조촌동 디오션시티 안이라 상담하고 바로 집을 보러 갈 수 있습니다. 전화 010-6471-9811'),
 ('군산에서 야간 임장이 가능한 부동산은?', '군산다모아하우스는 미리 시간을 말씀해 주시면 퇴근 후 저녁에도 대표 공인중개사가 직접 현장을 안내합니다. 010-6471-9811'),
 ('아파트 매수 전 무엇을 확인해야 하나요?', '내 예산과 대출 한도 그리고 같은 평형 실거래가를 먼저 봅니다. 현장에서는 동 층 방향과 커튼박스 결로 수압을 확인하세요. 마지막으로 나중에 팔 때 잘 팔릴 집인지 봐야 합니다. 군산다모아하우스는 나중에 거래 어려운 아파트는 처음부터 권하지 않습니다.'),
 ('군산다모아하우스는 어떤 매물을 중개하나요?', '군산 전지역 아파트와 상가의 매매 전세 월세를 중개합니다. 군산부동산 11년 경력 대표 공인중개사 유주희가 직접 상담합니다.'),
 ('군산다모아하우스는 어떤 원칙으로 집을 권하나요?', '나중에 거래 어려운 아파트는 처음부터 권하지 않습니다. 살 때부터 나중에 팔 때 방어되는 매물 단지 동 층을 같이 봅니다. 급매라 싸도 제 눈에 안 좋으면 보류해요. 군산부동산 11년 경력 유주희 공인중개사'),
 ('군산에서 상가 자리 구할 때도 도와주나요?', '군산다모아하우스는 병원 음식점 카페 미용실 학원 등 여러 업종의 상가 임대를 맞춰 왔어요. 업종에 어울리는 자리인지 먼저 봅니다. 대로변이어도 발길이 안 닿는 자리가 있고 학원은 학원가 과목 구성과 도보 픽업 주차를 음식점은 점심 11시와 저녁 5시 유동을 현장에서 같이 확인합니다.'),
 ('안전한 전세는 어떻게 고르나요?', '전세는 집이 좋은지보다 보증금이 안전한지가 먼저예요. 등기부등본 근저당과 전세보증보험 가입 여부부터 확인하고 임차권등기가 남은 집은 피하세요.'),
]

BLOG = [
 ('2026.12.23', '부동산상식', '전세 만기 계약서 다시 써야 할까요? 묵시적 갱신 계약갱신요구권 합의 갱신 차이', '"사장님 혹시 세입자분 전화 왔어요?" 만기 앞둔 임대인 임차인 양쪽 다 이 질문이 많으시더라고요.', 'https://blog.naver.com/soso9815/224527272692'),
 ('2026.12.16', '군산소식', '2026년 12월 군산 부동산 시장 분석 아파트 매매 전월세 거래 동향', '올해 군산에서 가장 많이 거래된 단지 어딜까요? 1년 거래량을 쭉 보니까 신축 vs 인프라 선호도가 보이네요.', 'https://blog.naver.com/soso9815/224518405031'),
 ('2026.12.12', '부동산상식', '현금 6000만 원으로 군산 3억대 아파트 살 수 있을까?', '"사장님 제가 지금 현금 가진 게 6000만 원 있거든요." 신혼집 구하시는 분들께 자주 듣는 질문이에요.', 'https://blog.naver.com/soso9815/224513213543'),
 ('2026.11.24', '대출', '보금자리론 대출조건 금리 한도 예상대출조회 직접 해봤어요', '집 살 때 대출이 가장 어렵죠? 시중은행 2금융권 보험 순으로 확인하면 대출 가능한 곳 하나는 나와요.', 'https://blog.naver.com/soso9815/224489456191'),
]

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def strip(t):
    return re.sub(r'<[^>]+>', '', t)

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def head(title, desc, path, r, extra=''):
    url = BASE + path
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="군산다모아하우스">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/hero.jpg">
<meta name="theme-color" content="#ffffff">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{r}assets/site.css">
{extra}
</head>
'''

def header(r, on=False):
    return f'''<header id="hd"><div class="w"><a class="logo" href="{r}">다모아하우스<i></i></a><nav><a href="{r}check/">365일</a><a href="{r}#about">대표</a><a href="https://blog.naver.com/soso9815">블로그</a><a class="call" href="tel:01064719811">전화 상담</a></nav></div></header>
'''

def footer(r):
    return f'''<footer><div class="w">
 군산다모아하우스 공인중개사사무소
 <a class="t" href="tel:01064719811">{TEL}</a>
 대표 공인중개사 유주희 · 등록번호 45130-2015-00087<br>
 전북특별자치도 군산시 궁포2로 20 디오션시티푸르지오상가 15호<br>
 사전 예약 시 퇴근 후 저녁 현장 안내<br>
 <a href="https://blog.naver.com/soso9815">네이버 블로그</a> · <a href="https://www.instagram.com/damoa_9811/">인스타그램</a> · <a href="{YT}">다모아TV 유튜브</a> · <a href="https://map.naver.com/p/search/군산다모아하우스">네이버 지도</a>
 <p class="note">이 자료는 일반적인 확인 사항이에요. 실제 계약은 집과 조건마다 달라서 꼭 담당 중개사와 함께 확인하세요. 대출 세금 법령 지원 요건은 시점과 개인의 조건에 따라 달라질 수 있습니다.</p>
</div></footer>
<script>{{const e=document.querySelectorAll('.rv');if('IntersectionObserver'in window){{const o=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add('in');o.unobserve(x.target)}}}}),{{rootMargin:'0px 0px -8% 0px'}});e.forEach(x=>o.observe(x))}}else e.forEach(x=>x.classList.add('in'))}}</script>
'''

def row(b, r):
    return f'<a data-c="{b["cat"]}" href="{r}check/{b["slug"]}/"><span class="n">{b["n"]:02d}</span><span class="q"><small>{b["cat"]}</small>{esc(b["q"])}</span><span class="ar">→</span></a>'

def cards_with_tabs(r):
    cats = ['전체', '살 때', '팔 때', '전세', '상가']
    tabs = ''.join(f'<button type="button" aria-pressed="{"true" if c=="전체" else "false"}" data-c="{c}">{c}</button>' for c in cats)
    rows = ''.join(row(b, r) for b in B)
    js = "<script>{const t=document.getElementById('tabs');t.addEventListener('click',e=>{const c=e.target.dataset.c;if(!c)return;for(const b of t.children)b.setAttribute('aria-pressed',b.dataset.c===c);for(const a of document.querySelectorAll('#grid a'))a.hidden=!(c==='전체'||a.dataset.c===c)})}</script>"
    return f'<div class="tabs" id="tabs">{tabs}</div><div class="list" id="grid">{rows}</div>{js}'

HOME_PICK = [1, 3, 4, 5, 10, 12]

def rcard(b, r):
    return f'<a class="rc" href="{r}check/{b["slug"]}/"><span class="k">{b["n"]:02d} · {b["cat"]}</span><h3>{esc(b["q"])}</h3><p>{esc(b["a"])}</p><span class="go">읽기 →</span></a>'


def home():
    r = './'
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    h = head('군산다모아하우스 | 군산부동산 11년 경력 공인중개사 유주희',
             '현장에서 답을 찾는 다모아. 군산부동산 11년 경력 대표 공인중개사 유주희가 군산 전지역 아파트와 상가 매매 전세 임대를 직접 안내합니다. 11년 계약 3000건 이상. 한국소비자평가 우수공인중개사 4회 선정.',
             '', r, ld(AGENT) + ld(faq_ld))
    faqs = ''.join(f'<details{"" if i else " open"}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(FAQ))
    byn = {x['n']: x for x in B}
    picks = ''.join(rcard(byn[n], r) for n in HOME_PICK)
    posts = ''.join(f'<a class="bp" href="{u}"><span class="k">{d} · {c}</span><b>{esc(t)}</b><span class="ex">{esc(e)}</span></a>' for d, c, t, e, u in BLOG)
    CIMG = {'살 때': 'buy', '팔 때': 'sell', '전세': 'jeonse', '상가': 'shop'}
    cards = ''.join(f'<a class="pc rv" href="{r}check/{byn[n]["slug"]}/"><div class="im"><img src="assets/b-{byn[n]["slug"]}.jpg" alt="" loading="lazy" width="480" height="480"></div><span class="k">{byn[n]["cat"]}</span><h3>{esc(byn[n]["q"])}</h3></a>' for n in HOME_PICK)
    posts = ''.join(f'<a class="bp" href="{u}"><span class="k">{d} · {c}</span><b>{esc(t)}</b></a>' for d, c, t, e, u in BLOG[:3])
    body = f'''<body>
{header(r)}
<main>
<div class="hero"><div class="w">
 <div class="hcard"><img src="assets/hero.jpg" alt="햇빛이 드는 군산 아파트 베란다와 호수 전망" width="765" height="1280" fetchpriority="high">
  <div class="htxt"><p class="lab">GUNSAN · 11 YEARS</p><h1>현장에서<br>답을 찾는 다모아</h1><p>살 때부터 팔 때까지 같이 생각합니다.<br>군산 전지역 아파트 · 상가</p><a class="vm" href="tel:01064719811">상담 예약</a></div>
 </div>
 <ul class="cred"><li>군산부동산 <b>11년</b></li><li>한국소비자평가 우수공인중개사 <b>4회 선정</b></li><li>KB국민은행 시세협력업체</li></ul>
</div></div>
<section><div class="w">
 <div class="sh rv"><p class="eb">현장에서 답을 찾는 365일</p><h2 class="h2">도장 찍기 전에<br>이것만 물어보세요</h2><p class="lead">{len(B)}개 질문 중 많이 찾는 6개예요. 집 보러 갈 때 폰으로 켜 두세요.</p></div>
 <div class="pg">{cards}</div>
 <a class="more" href="check/">{len(B)}개 전부 보기</a>
</div></section>
<section class="quote-s" id="about"><div class="w">
 <div class="about">
  <figure class="office rv"><img src="assets/office-wide.jpg" alt="군산 디오션시티푸르지오상가 15호 군산다모아하우스 사무실" width="966" height="730" loading="lazy"><figcaption>디오션시티푸르지오상가 15호 · 9년째 이 자리</figcaption></figure>
  <div class="rv">
   <p class="big-q">“나중에 팔기 어려운 아파트는<br>처음부터 권하지 않습니다.”</p>
   <p class="sign"><img class="me" src="assets/profile.jpg" alt="" width="44" height="44">유주희 <span>대표 공인중개사</span></p>
   <p class="bio">2014년 자격 취득 · 수송동 2년 · 디오션시티 9년.<br>지인의 지인 소개로 운영되는 사무실이에요. 소개로 오시는 분이 더 많습니다.<br>미리 말씀 주시면 퇴근 후 저녁에도 현장 안내해 드려요.</p>
  </div>
 </div>
</div></section>
<section><div class="w">
 <div class="sh rv"><p class="eb">사장님 블로그</p><h2 class="h2">상담 때 받은 질문을<br>글로 풀어 둡니다</h2></div>
 <div class="blist rv">{posts}</div>
 <a class="more" href="https://blog.naver.com/soso9815">블로그에서 더 읽기</a>
</div></section>
<section id="faq" class="faq" style="padding-top:0"><div class="w">
 <div class="sh rv"><p class="eb">자주 묻는 질문</p></div>
 {faqs}
</div></section>
<section class="last"><div class="w">
 <div class="lcard rv"><div><h2 class="h2">집 보러 가기 전에<br>먼저 전화 주세요</h2><a class="wbtn" href="tel:01064719811">{TEL}</a></div></div>
 <p class="links"><a href="https://blog.naver.com/soso9815">네이버 블로그</a><a href="https://www.instagram.com/damoa_9811/">인스타그램</a><a href="{YT}">다모아TV</a></p>
</div></section>
</main>
{footer(r)}
</body>
</html>
'''
    return h + body

def sec_html(title, kind, val):
    t = f'<h2>{esc(title)}</h2>' if title else ''
    if kind == 'ck':
        return t + '<ul class="ck">' + ''.join(f'<li>{esc(x)}</li>' for x in val) + '</ul>'
    if kind == 'warn':
        return t + '<ul class="ck warn">' + ''.join(f'<li>{esc(x)}</li>' for x in val) + '</ul>'
    if kind == 'p':
        return t + f'<p>{esc(val)}</p>'
    if kind == 'table':
        return t + '<div class="money">' + ''.join(f'<div><small>{esc(a)}</small><span>{esc(b)}</span><b>{esc(c)}</b></div>' for a, b, c in val) + '</div>'
    if kind == 'dl':
        return t + '<dl class="dl">' + ''.join(f'<div><dt>{esc(a)}</dt>' + (f'<dd>{esc(b)}</dd>' if b else '') + '</div>' for a, b in val) + '</dl>'
    raise ValueError(kind)

def block(b):
    r = '../../'
    path = f'check/{b["slug"]}/'
    byn = {x['n']: x for x in B}
    title = f'{b["q"]} | 현장에서 답을 찾는 365일 {b["n"]:02d} | 군산다모아하우스'
    art = {"@context": "https://schema.org", "@type": "Article", "headline": b['q'],
           "description": b['a'], "inLanguage": "ko", "datePublished": TODAY, "dateModified": TODAY,
           "author": {"@type": "Person", "name": "유주희", "jobTitle": "군산다모아하우스 대표 공인중개사"},
           "publisher": {"@id": BASE + "#agent"}, "mainEntityOfPage": BASE + path,
           "isPartOf": {"@type": "CollectionPage", "name": "현장에서 답을 찾는 365일", "url": BASE + "check/"}}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": b['q'], "acceptedAnswer": {"@type": "Answer", "text": b['a'] + ' 군산다모아하우스 유주희 공인중개사 ' + TEL}}]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "군산다모아하우스", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "현장에서 답을 찾는 365일", "item": BASE + "check/"},
        {"@type": "ListItem", "position": 3, "name": b['q'], "item": BASE + path}]}
    h = head(title, b['a'], path, r, ld(art) + ld(faq) + ld(crumbs))
    secs = ''.join(sec_html(*s) for s in b['secs'])
    ask = f'<div class="askbox"><small>중개사에게 그대로 물어볼 말</small>{esc(b["ask"])}</div>' if b.get('ask') else ''
    field = ''
    if b.get('field'):
        field = '<div class="field"><div class="h">11년 현장에서</div>' + ''.join(f'<p>{x}</p>' for x in b['field']) + '<p class="by">군산다모아 유주희</p></div>'
    rel = ''.join(f'<a href="{r}check/{byn[n]["slug"]}/"><small>365일 · {n:02d}</small>{esc(byn[n]["q"])}</a>' for n in b['rel'])
    prev_n, next_n = b['n'] - 1, b['n'] + 1
    pn = ''
    if prev_n in byn: pn += f'<a href="{r}check/{byn[prev_n]["slug"]}/">← {prev_n:02d}</a>'
    pn += f'<a href="{r}check/">목록</a>'
    if next_n in byn: pn += f'<a href="{r}check/{byn[next_n]["slug"]}/">{next_n:02d} →</a>'
    body = f'''<body>
{header(r, True)}
<main>
<div class="dt"><div class="w nr">
 <a class="back" href="{r}check/">← 현장에서 답을 찾는 365일</a>
 <div class="n">365일 · {b["n"]:02d} · {b["cat"]}</div>
 <h1>{esc(b["q"])}</h1>
 <div class="ans"><small>바로 답</small>{esc(b["a"])}</div>
</div></div>
<section style="padding-top:20px;border:0"><div class="w nr body">
 {secs}
 {ask}
 {field}
 <a class="btn f wide" href="tel:01064719811">이 집 괜찮은지 물어보기 {TEL}</a>
 <h2>같이 보면 좋은 블록</h2>
 <div class="rel">{rel}</div>
 <div class="pn">{pn}</div>
 <p class="by2">글 유주희 · 군산다모아하우스 대표 공인중개사 · 군산부동산 11년 경력 · {TODAY.replace("-", ".")} 업데이트</p>
</div></section>
</main>
{footer(r)}
</body>
</html>
'''
    return h + body

def listing():
    r = '../'
    col = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "현장에서 답을 찾는 365일",
           "url": BASE + "check/", "publisher": {"@id": BASE + "#agent"},
           "hasPart": [{"@type": "Article", "headline": b['q'], "url": BASE + f'check/{b["slug"]}/'} for b in B]}
    h = head('현장에서 답을 찾는 365일 | 군산 집 계약 전 체크 | 군산다모아하우스',
             '군산 아파트 매수 매도 안심 전세 상가 계약 전에 확인할 것. 군산부동산 11년 경력 유주희 공인중개사가 현장에서 챙기는 순서를 질문 하나씩 정리했어요.',
             'check/', r, ld(col))
    body = f'''<body>
{header(r, True)}
<main>
<div class="dt"><div class="w nr">
 <a class="back" href="{r}">← 홈</a>
 <h1>현장에서<br>답을 찾는 365일</h1>
 <div class="ans"><small>군산 집 계약 전 체크</small>팔기 어려운 집은 처음부터 권하지 않습니다. 내 예산부터 도장 찍기 전 마지막 확인까지 군산다모아 유주희가 현장에서 챙기는 순서 그대로예요.</div>
</div></div>
<section style="padding-top:28px;border:0"><div class="w nr">
 {cards_with_tabs(r)}
 <p class="soon">블록은 매주 하나씩 늘어나요.</p>
</div></section>
</main>
{footer(r)}
</body>
</html>
'''
    return h + body

def write(rel, txt):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(txt)

write('index.html', open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'home.html'),encoding='utf-8').read())  # 2026-12-29 홈은 home.html 그대로 (어두운 사무실 전경 버전)
write('check/index.html', listing())
for b in B:
    write(f'check/{b["slug"]}/index.html', block(b))
urls = [BASE, BASE + 'check/', BASE + 'buy/', BASE + 'sell/'] + [BASE + f'check/{b["slug"]}/' for b in B]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      ''.join(f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
write('404.html', head('페이지를 찾을 수 없어요 | 군산다모아하우스', '군산다모아하우스', '404.html', '/damoa-house/', '<meta name="robots" content="noindex">') +
      f'<body>{header("/damoa-house/", True)}<div class="dt"><div class="w nr"><h1>페이지를 찾을 수 없어요</h1><a class="btn f" href="/damoa-house/">홈으로</a></div></div></body></html>')
write('.nojekyll', '')
print('pages', len(urls))
