# 네이버 블로그 RSS → 홈 "블로그" 가로 카드 (매일 자동 실행: .github/workflows/blog.yml)
import re,html,os,urllib.request,io
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_IDS={'224500726339','224482937133'}  # 팔린 매물 글 (이편한 102동 14층 24평, 104동 25층 34평 급매)
SKIP_WORDS=['102동 14층','104동 25층']  # 팔린 매물
SKIP_CATS={'일상'}
def get(u):
  r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Referer':'https://blog.naver.com/'})
  return urllib.request.urlopen(r,timeout=20).read()
x=get('https://rss.blog.naver.com/soso9815.xml').decode('utf-8')
cd=lambda s:html.unescape(re.sub(r'<!\[CDATA\[|\]\]>','',s or '')).strip()
cards=[]
for it in re.findall(r'<item>(.*?)</item>',x,re.S):
  t=cd(re.search(r'<title>(.*?)</title>',it,re.S).group(1))
  cat=cd((re.search(r'<category>(.*?)</category>',it,re.S) or [None,''])[1] if re.search(r'<category>',it) else '')
  cat=cd(re.search(r'<category>(.*?)</category>',it,re.S).group(1)) if '<category>' in it else ''
  g=re.search(r'<guid>(.*?)</guid>',it).group(1).strip();pid=g.rsplit('/',1)[-1]
  if pid in SKIP_IDS or cat in SKIP_CATS or any(w in t for w in SKIP_WORDS): continue
  d=re.search(r'<pubDate>\w+, (\d+) (\w+) (\d+)',it);mon={'Jan':1,'Feb':2,'Mar':3,'Apr':4,'May':5,'Jun':6,'Jul':7,'Aug':8,'Sep':9,'Oct':10,'Nov':11,'Dec':12}[d.group(2)]
  date=f'{d.group(3)}.{mon:02d}.{int(d.group(1)):02d}'
  m=re.search(r'<img src="([^"]+)"',it);img=''
  if m:
    fn=f'assets/blog/{pid}.jpg';p=os.path.join(ROOT,fn)
    if not os.path.exists(p):
      try:
        u=m.group(1)
        im=Image.open(io.BytesIO(get(u))).convert('RGB');w,h=im.size;s=min(w,h)
        im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s));im.thumbnail((360,360));im.save(p,quality=82)
      except Exception as e: print('img fail',pid,e);fn=''
    img=fn if fn and os.path.exists(p) else ''
  cards.append((date,cat,t,g,img))
  if len(cards)>=24: break
E=html.escape
out='<div class="bsc">'+''.join(
 f'<a class="bc" href="{g}">'+(f'<img src="./{img}" alt="" loading="lazy">' if img else '<span class="noimg"></span>')+f'<span class="k">{E(cat)} · {date}</span><b>{E(t)}</b></a>'
 for date,cat,t,g,img in cards)+'</div>'
for f in ['index.html','_gen/home.html']:
  p=os.path.join(ROOT,f);s=open(p,encoding='utf-8').read()
  s=re.sub(r'<!--BLOG-->.*?<!--/BLOG-->','<!--BLOG-->'+out+'<!--/BLOG-->',s,flags=re.S)
  open(p,'w',encoding='utf-8').write(s)
print(len(cards),'cards')
