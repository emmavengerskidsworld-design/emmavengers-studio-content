"""Freesound CC0 candidate search for the Creator Essentials curation (key read from local.properties, never printed)."""
import json, re, sys, urllib.request, urllib.parse, os, time
def key():
    k=[l.split('=',1)[1].strip() for l in open('/workspace/emmavengers-android/local.properties') if l.startswith('freesoundKey')][0]
    parts=[p for p in re.split(r'[^A-Za-z0-9]+',k) if p]; return next((p for p in parts if len(p)==40),k)
K=key()
FIELDS='id,name,duration,license,username,avg_rating,num_ratings,num_downloads,tags,previews,url,samplerate,channels'
def search(q, dmin, dmax, sort='downloads_desc', n=150):
    flt='license:"Creative Commons 0" duration:[%s TO %s]'%(dmin,dmax)
    u='https://freesound.org/apiv2/search/text/?format=json&query='+urllib.parse.quote(q)+'&filter='+urllib.parse.quote(flt)+'&fields='+FIELDS+'&page_size=%d&sort=%s&token='%(n,sort)+urllib.parse.quote(K)
    for a in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=30))['results']
        except urllib.error.HTTPError as e:
            print('HTTP',e.code,file=sys.stderr); time.sleep(3)
        except Exception as e: print('ERR',type(e).__name__,file=sys.stderr); time.sleep(3)
    return []
def sound(i):
    u='https://freesound.org/apiv2/sounds/%d/?format=json&fields=%s&token='%(i,FIELDS+',description')+urllib.parse.quote(K)
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json'}),timeout=30))
BAD=re.compile(r'synth|8.?bit|chiptune|bfxr|sfxr|beep|generated|lofi|retro|game loop|music|song|loop', re.I)
def good(r, minr=4.0, minv=3):
    if 'publicdomain/zero' not in r['license']: return False
    if r['num_ratings']<minv or r['avg_rating']<minr: return False
    return True
