import hashlib
import requests,concurrent.futures as f,pathlib
root=pathlib.Path('gis/raw')
root.mkdir(exist_ok=True)
url='https://download.geofabrik.de/asia/india/western-zone/western-zone-261214.osm.pbf'
size=224714082
step=4000000
def part(i):
    end=min(i+step,size)-1
    for _ in range(4):
        try:
            data=requests.get(url,headers={'Range':f'bytes={i}-{end}'},timeout=35).content
            if len(data)==end-i+1:return data
        except requests.RequestException:pass
    raise ValueError(i)
def verify(path,sha):
    return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==sha
target=root/'region.osm.pbf'
digest='bd836b3b857868ab07e418c87a61287041e10bdf9da2379b715b9fa03d315c9c'
if not verify(target,digest):
    with f.ThreadPoolExecutor(6) as pool, (root/'region.part').open('wb') as out:
        for data in pool.map(part,range(0,size,step)):out.write(data)
    assert verify(root/'region.part',digest)
    (root/'region.part').replace(target)
for n in [19,20]:
    path=root/f'{n}.gz'
    if not path.exists():
        r=requests.get(f'https://s3.amazonaws.com/elevation-tiles-prod/skadi/N{n}/N{n}E073.hgt.gz')
        r.raise_for_status()
        path.write_bytes(r.content)
    assert verify(path,['ad0f863a870f4412c6c9eca2908bd3a8d91563100fe821b65c3ef2a62c56f2bd','c6b8406c92060e78c74ee75d10b023af0e77ef5d830d1cd19c93e489daf4e60c'][n-19])
