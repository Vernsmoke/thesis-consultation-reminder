"""Live controlled final workflow. Never exports passwords or bearer tokens."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import json, ssl, urllib.request, urllib.error, uuid, time, argparse

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'submissions/week-18'
def now(): return datetime.now(timezone(timedelta(hours=8))).isoformat()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', default='https://localhost:8443/api')
    args = parser.parse_args()
    context = ssl.create_default_context(cafile=str(ROOT/'backend/storage/app/private/tls-week18/ca.crt'))
    results, tokens = [], {}
    started = now()
    password = next(x.split('=',1)[1].strip().strip('\"\'') for x in (ROOT/'backend/.env').read_text().splitlines() if x.startswith('DEMO_PASSWORD='))
    def call(method, path, body=None, role=None, key=None):
        headers = {'Accept':'application/json'}
        if role: headers['Authorization']='Bearer '+tokens[role]
        if key: headers['Idempotency-Key']=key
        if body is not None: headers['Content-Type']='application/json'
        req=urllib.request.Request(args.base+path, data=json.dumps(body).encode() if body is not None else None, headers=headers, method=method)
        start=time.monotonic()
        try: response=urllib.request.urlopen(req,context=context,timeout=10)
        except urllib.error.HTTPError as error: response=error
        with response:
            return response.status,json.loads(response.read()),response.headers.get('X-Correlation-ID'),round((time.monotonic()-start)*1000,2)
    def check(id, method, path, expected, body=None, role=None, key=None, predicate=None):
        status,data,cid,elapsed=call(method,path,body,role,key)
        passed=status==expected and (predicate(data) if predicate else True)
        results.append(dict(id=id,method=method,path=path,expected=expected,actual=status,passed=passed,correlation_id=cid,elapsed_ms=elapsed,time=now(),safe_message=data.get('message'),request=body))
        if not passed: raise AssertionError(f'{id}: expected {expected}, got {status}')
        return data
    try:
        for role in ['student','adviser','panel','coordinator','otherstudent']:
            status,data,_,_=call('POST','/login',{'email':role+'@example.test','password':password})
            if status!=200: raise AssertionError(f'{role} sign-in: {status}')
            tokens[role]=data['token']
        password=''
        stamp=uuid.uuid4().hex
        future=(datetime.now(timezone.utc)+timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M:%SZ')
        body=dict(agenda='Week 18 fictional final consultation review',scheduled_at=future,adviser_id=2,panel_id=3)
        check('F01','GET','/consultations',401)
        check('F02','POST','/consultations',422,{'agenda':'bad'},'student','w18_bad_'+stamp)
        created=check('F03','POST','/consultations',201,body,'student','w18_'+stamp)
        cid=created['id']
        check('F04','POST','/consultations',200,body,'student','w18_'+stamp,lambda d:d.get('replayed') is True and d['id']==cid)
        check('F05','POST','/consultations',409,dict(body,agenda='Changed fictional final request'),'student','w18_'+stamp)
        check('F06','GET','/automation',403,role='student')
        check('F07','PATCH',f'/consultations/{cid}',403,{'status':'confirmed'},'panel')
        check('F08','PATCH',f'/consultations/{cid}',200,{'status':'confirmed'},'adviser')
        action=check('F09','POST',f'/consultations/{cid}/actions',201,{'description':'Revise fictional consultation agenda','due_at':future},'adviser')
        aid=action['id']
        check('F10','PATCH',f'/actions/{aid}/complete',403,{},'otherstudent')
        check('F11','PATCH',f'/actions/{aid}/complete',200,{},'student')
        check('F12','PATCH',f'/consultations/{cid}',200,{'status':'completed'},'adviser')
        check('F13','PATCH',f'/consultations/{cid}',409,{'status':'confirmed'},'adviser')
        check('F14','GET','/consultations?per_page=100',200,role='panel',predicate=lambda d:any(c['id']==cid and c['status']=='completed' for c in d['data']))
        check('F15','PATCH','/actions/999999/complete',404,{},'student')
        check('F16','GET','/automation',200,role='coordinator',predicate=lambda d:'metrics' in d)
        env=check('F17','POST','/secure-exchange/envelopes',201,{'consultation_id':cid},'coordinator')['envelope']
        altered=dict(env,tag=('A' if env['tag'][0]!='A' else 'B')+env['tag'][1:])
        # Do not retain cryptographic envelopes in the public request record.
        check('F18','POST','/secure-exchange/receive',422,altered,'adviser')
        check('F19','POST','/secure-exchange/receive',200,env,'adviser')
        check('F20','POST','/secure-exchange/receive',409,env,'adviser')
        for row in results:
            if row['path']=='/secure-exchange/receive': row['request']='Server-generated authenticated envelope; altered tag for F18; same envelope replay for F20. No key or ciphertext exported.'
    finally:
        for role in tokens:
            try: call('POST','/logout',{},role)
            except Exception: pass
        for row in results:
            if row['path']=='/secure-exchange/receive': row['request']='Controlled server envelope omitted; see repeatable script.'
        record=dict(started_at=started,completed_at=now(),timezone='Asia/Manila',source='Week 18 working tree based on a63da6e; application banner polish only',transport='local HTTPS with explicit isolated CA trust; simulated notifications',results=results,total=len(results),passed=sum(x['passed'] for x in results))
        (OUT/'tests/final-api-results.json').write_text(json.dumps(record,indent=2)+'\n')
    print(f'PASS {len(results)}/{len(results)} final live HTTPS scenarios')

if __name__=='__main__': main()
