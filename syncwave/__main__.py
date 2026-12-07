import argparse,json
from .sync import sync
def main():
    p=argparse.ArgumentParser()
    p.add_argument('source');p.add_argument('destination')
    p.add_argument('--apply',action='store_true')
    p.add_argument('--overwrite',action='store_true')
    a=p.parse_args()
    try:
        r=sync(a.source,a.destination,a.apply,a.overwrite)
        print(json.dumps({'applied':a.apply,'files':r},indent=2,ensure_ascii=True))
        return int(any(x['action']=='conflict' for x in r))
    except (ValueError,OSError) as e: p.exit(2,str(e)+'\n')
if __name__=='__main__': raise SystemExit(main())
