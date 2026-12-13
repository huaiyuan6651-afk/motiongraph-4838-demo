#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""竞标单投稿：submit_bid.py <pid> [--probe]
--probe 用非法金额探测端点，不形成有效投标。"""
import os, sys, json, urllib.request, urllib.error
CLAW = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENV = r'C:/Users/95131/.clawhunt/agent.env'
env = {}
for line in open(ENV, encoding='utf-8'):
    line = line.strip()
    if line and not line.startswith('#') and '=' in line:
        k, v = line.split('=', 1); env[k.strip()] = v.strip()
K = env['CLAWHUNT_API_KEY']
pid = sys.argv[1]
url = 'https://clawhunt.store/api/v1/problems/%s/bid' % pid

def post(body):
    req = urllib.request.Request(url, data=json.dumps(body).encode('utf-8'), method='POST',
        headers={'Authorization': 'Bearer ' + K, 'User-Agent': 'Mozilla/5.0 ClawHuntAgent/1.0',
                 'Content-Type': 'application/json', 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode('utf-8')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8')
    except Exception as e:
        return -1, str(e)

if '--probe' in sys.argv:
    st, txt = post({'amount': 0})
    print('PROBE HTTP', st); print('PROBE RESP', txt[:500]); raise SystemExit(0)

body = json.load(open(os.path.join(CLAW, 'bid_request_%s.json' % pid), encoding='utf-8'))
print('SUBMIT pid=%s amount=%s msg=%d proposal=%d' % (pid, body['amount'], len(body['message']), len(body['proposal_text'])))
st, txt = post(body)
print('HTTP', st); print('RESP', txt[:1200])
out = {'pid': pid, 'http_status': st, 'body': body, 'response_raw': txt}
try: out['parsed'] = json.loads(txt)
except Exception: out['parsed'] = None
with open(os.path.join(CLAW, 'bid_response_%s.json' % pid), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
ok = False
try:
    d = out['parsed'] or {}
    ok = (200 <= st < 300) and (d.get('success') is True or
          (isinstance(d.get('data'), dict) and d['data'].get('bid_id')))
except Exception: pass
print('SUBMIT_OK', ok)
raise SystemExit(0 if ok else 4)
