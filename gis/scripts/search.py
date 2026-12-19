import json,re,sys,collections
seen=set()
count=collections.Counter()
for line in open('gis/raw/local.jsonl',encoding='utf8'):
 k,i,t,c=json.loads(line)
 count[k]+=1
 n=t.get('name:en',t.get('name',''))
 key=(n,k)
 if re.search(sys.argv[1],n,re.I) and key not in seen:
    print(k,i,n,c[:1] if k!='n' else c, t.get('place',''),t.get('railway',''),t.get('highway',''))
    seen.add(key)
print(count)
