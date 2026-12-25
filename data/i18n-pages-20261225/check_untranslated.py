#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dpick.net 다국어 미번역 자동 탐지 (5개 페이지 + 기사 상세) — CI/로컬 공용.

사용:
  python3 check_untranslated.py --packs live/i18n [--patches patches/by_pack] [--catalog catalog_ui.json] [--out report.json]

--packs   : {lang}.{pack}.json 형태의 정적 번역 팩 폴더 (예: 사이트의 /assets/i18n 를 언어별로 받아둔 폴더)
--patches : by_pack/{lang}.{pack}.patch.json (패치 적용 후 상태 검사; 생략 시 라이브 상태 그대로 검사)
--catalog : pages-i18n 스캔 카탈로그 JSON ({page: [한국어 원문, ...]}) — 각 페이지가 실제로 불러오는 팩의 DICT에 있는지 검사
--live    : (선택) https://dpick.net 에서 팩을 직접 받아 검사 (Cloudflare 403 이면 --packs 사용)

검사 항목:
  E1 키 누락   : 같은 팩의 다른 언어에 있는 키가 이 언어에 없음
  E2 빈 값      : 번역문이 빈 문자열
  E3 플레이스홀더 불일치 : 원문의 {x} 집합과 번역문의 {x} 집합이 다름
  E4 금지 브랜드 : Deficnet/DPIC/DICNET/DPICNET 등 오역 브랜드
  E5 카탈로그 미커버 : 스캔된 페이지 UI 원문이 해당 페이지 DICT에 없음 (--catalog 사용 시)
  W1 잔존 한글 : 번역문에 한글 포함 (고유명사·URL 허용목록 제외하고 경고)
종료코드: E가 하나라도 있으면 1, 없으면 0.
"""
import argparse, json, os, re, sys, urllib.request

LANGS=['en','ja','zh','th','lo','km','fr','ru','vi']
# i18n.js detectPagePacks() 미러
PAGE_PACKS={
 '/': ['ui','home','articles-index'],
 '/community': ['ui','articles-index'],
 '/deals': ['ui','articles-index'],
 '/ranking': ['ui','articles-index'],
 '/original': ['ui','articles-index'],
 '/articles/*': ['ui','articles','articles-index'],
}
PLACEHOLDER=re.compile(r'\{[a-zA-Z]+\}')
BAD_BRAND=re.compile(r'Deficnet|Déficnet|DPIC(?!k)|DICNET|PICNET|Dpicknet|Dpik\b|ディピネット|ディフィック|디피넷|赤字网|ดีพิค|Дипик|ДПИК', re.I)
HANGUL=re.compile(r'[\uac00-\ud7a3]')
# 잔존 한글로 허용할 고유명사/링크 조각 (표기 그대로 두는 것이 맞는 것들)
HANGUL_ALLOW=re.compile(r'11번가|G마켓|아이허브|내일ON다|내일온다|두쫀쿠|두쫀|방어|투더문|복지로|소상공인24|소상공인경영안정바우처|제주|울·리넨|레이온|앙고라|더쿠|보배드림|법령/|제128조|제12|제125조|대한민국|화천|산천어|롯데월드타워|한강|청계천|광화문|DDP|서울|부산|김치|고민|자격|끓|정리|독거미|삼성|기준у|투어|패스|티켓|체험|축제|행사|일정|이용|무료|입장|예약|운영|기간|장소|위치|주차|교통|지하철|버스|기차|공항|호텔|리조트|맛집|카페|시장|백화점|마트|편의점|약국|병원|은행|ATM|와이파이|유심|로밍|eSIM')

def load_json(p):
    with open(p,encoding='utf-8') as f: return json.load(f)

def fetch_live(base, ver='', dest=None):
    langs=LANGS; packs=['ui','home','articles-index','articles']
    os.makedirs(dest, exist_ok=True)
    for l in langs:
        for p in packs:
            url=f"{base.rstrip('/')}/assets/i18n/{l}/{p}.json" + (f'?v={ver}' if ver else '')
            req=urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0 Safari/537.36'})
            try:
                with urllib.request.urlopen(req, timeout=30) as r: raw=r.read().decode('utf-8')
            except Exception as e:
                print(f'  [live] {l}/{p}: {e}', file=sys.stderr); raw='{}'
            open(os.path.join(dest, f'{l}.{p}.json'),'w',encoding='utf-8').write(raw)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--packs', required=False)
    ap.add_argument('--patches', default=None)
    ap.add_argument('--catalog', default=None)
    ap.add_argument('--live', default=None)
    ap.add_argument('--out', default=None)
    ap.add_argument('--quiet', action='store_true')
    a=ap.parse_args()
    packs_dir=a.packs
    if a.live:
        packs_dir=os.path.join(os.path.dirname(os.path.abspath(__file__)), '.live_packs')
        fetch_live(a.live, dest=packs_dir)
    if not packs_dir: ap.error('--packs 또는 --live 필요')

    PACKS=['ui','home','articles-index','articles']
    base={}
    for l in LANGS:
        for p in PACKS:
            fp=os.path.join(packs_dir, f'{l}.{p}.json')
            base[(l,p)]=load_json(fp) if os.path.exists(fp) else {}
    if a.patches:
        for l in LANGS:
            for p in PACKS:
                fp=os.path.join(a.patches, f'{l}.{p}.patch.json')
                if os.path.exists(fp):
                    base[(l,p)].update(load_json(fp))

    errors=[]; warnings=[]
    # canonical key sets = union over languages
    for p in PACKS:
        canon=set()
        for l in LANGS: canon |= set(base[(l,p)])
        for l in LANGS:
            d=base[(l,p)]
            missing=sorted(canon-set(d))
            for k in missing: errors.append({'code':'E1','lang':l,'pack':p,'key':k,'msg':'키 누락'})
            for k,v in d.items():
                if not isinstance(v,str) or not v.strip():
                    errors.append({'code':'E2','lang':l,'pack':p,'key':k,'msg':'빈 값'})
                    continue
                if PLACEHOLDER.findall(k) and sorted(PLACEHOLDER.findall(k))!=sorted(PLACEHOLDER.findall(v)):
                    errors.append({'code':'E3','lang':l,'pack':p,'key':k,'val':v[:80],'msg':'플레이스홀더 불일치'})
                if BAD_BRAND.search(v):
                    errors.append({'code':'E4','lang':l,'pack':p,'key':k,'val':v[:80],'msg':'금지 브랜드'})
                if HANGUL.search(v):
                    leftover=HANGUL_ALLOW.sub('', v)
                    if HANGUL.search(leftover):
                        warnings.append({'code':'W1','lang':l,'pack':p,'key':k,'val':v[:120],'msg':'번역문 내 잔존 한글'})

    if a.catalog:
        cat=load_json(a.catalog)
        for page, strings in cat.items():
            pk=PAGE_PACKS.get(page, PAGE_PACKS['/'])
            for l in LANGS:
                merged={}
                for p in pk: merged.update(base[(l,p)])
                for s in strings:
                    if s not in merged:
                        errors.append({'code':'E5','lang':l,'page':page,'packs':'+'.join(pk),'key':s,'msg':'카탈로그 원문 미커버'})

    summary={'langs':LANGS,'packs':PACKS,'errors':len(errors),'warnings':len(warnings),
             'by_code':{}, 'per_lang':{}}
    for e in errors: summary['by_code'][e['code']]=summary['by_code'].get(e['code'],0)+1
    for l in LANGS:
        summary['per_lang'][l]={'errors':sum(1 for e in errors if e.get('lang')==l),'warnings':sum(1 for w in warnings if w.get('lang')==l)}
    if not a.quiet:
        print('== check_untranslated ==')
        print('langs', ','.join(LANGS))
        print('errors', len(errors), summary['by_code'])
        print('warnings', len(warnings))
        for l in LANGS:
            print(f"  {l}: errors={summary['per_lang'][l]['errors']} warnings={summary['per_lang'][l]['warnings']}")
        for e in errors[:15]: print('  E', e)
    if a.out:
        json.dump({'summary':summary,'errors':errors,'warnings':warnings}, open(a.out,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if errors else 0)

if __name__=='__main__':
    main()
