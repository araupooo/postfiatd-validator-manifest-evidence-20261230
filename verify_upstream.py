import pathlib,re,sys,urllib.request
PIN='0085a1ff885d6a446369cf73a4430f75af22be55'
ROOT=pathlib.Path(__file__).parent
index=(ROOT/'INDEX.md').read_text(); report=(ROOT/'REPORT.md').read_text(); harness=(ROOT/'harness.py').read_text()
pat=re.compile(r'- (C\d+) \| ([^:|]+):(\d+)-(\d+) \| `([^`]+)` \| (\S+)')
rows=pat.findall(index); assert len(rows)==6,len(rows)
cache={}
for claim,path,start,end,needle,case in rows:
    if path not in cache:
        url='https://raw.githubusercontent.com/postfiatorg/postfiatd/'+PIN+'/'+path
        cache[path]=urllib.request.urlopen(url,timeout=30).read().decode().splitlines()
    seg='\n'.join(cache[path][int(start)-1:int(end)])
    ok=needle in seg and claim in report and case in harness
    print(('PASS' if ok else 'FAIL'),claim,path+':'+start+'-'+end,needle,case)
    if not ok: sys.exit(1)
print('PIN',PIN); print('TOTAL',len(rows),'citations verified, 0 failed')
