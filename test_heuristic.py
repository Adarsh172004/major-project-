import urllib.request, urllib.parse, json, time
time.sleep(1)

all_tests = [
    ('i am feeling suicidal',             'Depressed'),
    ('feeling suicidal',                  'Depressed'),
    ('i want to kill myself',             'Depressed'),
    ('i want to end my life',             'Depressed'),
    ('i wanna die',                       'Depressed'),
    ('i have no reason to live',          'Depressed'),
    ('i am depressed',                    'Depressed'),
    ('i feel so sad and hopeless',        'Depressed'),
    ('i feel worthless',                  'Depressed'),
    ('i cant stop crying',                'Depressed'),
    ('life is pointless',                 'Depressed'),
    ('i am so happy today',               'Not Depressed'),
    ('life is great everything is good',  'Not Depressed'),
]

all_pass = True
for text, expected in all_tests:
    data = urllib.parse.urlencode({'text': text}).encode()
    req  = urllib.request.Request('http://127.0.0.1:5000/predict', data=data)
    r    = urllib.request.urlopen(req, timeout=5)
    resp = json.loads(r.read())
    sev  = resp.get('severity', {}).get('label', '?')
    conf = round(resp.get('confidence', 0) * 100, 1)
    pred = resp.get('prediction', '?')
    ok   = (pred == expected)
    if not ok:
        all_pass = False
    status = 'PASS' if ok else 'FAIL'
    print('{} [{} | {} | {}%] "{}"'.format(status, pred, sev, conf, text))

print()
print('ALL PASS' if all_pass else 'SOME TESTS FAILED')
