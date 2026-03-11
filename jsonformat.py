#!/usr/bin/env python3
"""jsonformat - JSON formatter with options. Zero deps."""
import sys,json
def main():
    compact='--compact' in sys.argv;indent=int(sys.argv[sys.argv.index('--indent')+1]) if '--indent' in sys.argv else 2
    sort='--sort' in sys.argv
    src=open(sys.argv[1]) if len(sys.argv)>1 and not sys.argv[1].startswith('-') else sys.stdin
    data=json.load(src)
    if compact:print(json.dumps(data,separators=(',',':'),sort_keys=sort))
    else:print(json.dumps(data,indent=indent,sort_keys=sort))
if __name__=='__main__':main()
