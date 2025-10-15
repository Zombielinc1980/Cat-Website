#!/usr/bin/env python3
"""Small test script to POST to /breed-info and print the response.
Uses urllib to avoid extra dependencies.
"""
import json
import urllib.request

URL = 'http://127.0.0.1:5000/breed-info'

def post_breed(breed):
    data = json.dumps({'breed': breed}).encode('utf-8')
    req = urllib.request.Request(URL, data=data, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=5) as res:
            body = res.read().decode('utf-8')
            print('Response:', body)
    except Exception as e:
        print('Request failed:', e)

if __name__ == '__main__':
    post_breed('Siamese')
