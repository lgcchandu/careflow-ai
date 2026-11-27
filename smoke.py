import urllib.request,json,time
base='http://localhost:3000/api/'
def call(path,method='GET'):
    return json.load(urllib.request.urlopen(urllib.request.Request(base+path,method=method),timeout=10))
for i in range(30):
    try:
        call('health');break
    except Exception:time.sleep(2)
else:raise RuntimeError('Service not ready')
call('seed','POST');assert call('analytics')['total']>=30
assert call('summary')['human_review_required']
print('HTTP integration smoke passed')
