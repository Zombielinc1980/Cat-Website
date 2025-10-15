#!/usr/bin/env python3
import json, urllib.request
url='http://127.0.0.1:5000/quiz'
payload={'lovesAttention':'y','beingActive':'y','superResponsible':'n'}
req=urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers={'Content-Type':'application/json'})
try:
    with urllib.request.urlopen(req, timeout=5) as r:
        print(r.read().decode('utf-8'))
except Exception as e:
    print('Request failed:', e)
