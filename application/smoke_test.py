"""Run local endpoint and calculator smoke checks without external services."""
from .server import Handler,SUMMARY,META
from http.server import ThreadingHTTPServer
from threading import Thread
from urllib.request import urlopen,Request
from urllib.error import HTTPError
import json

def main():
    srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    worker=Thread(target=srv.serve_forever,daemon=True); worker.start()
    url='http://127.0.0.1:'+str(srv.server_port)
    def get(path):
        with urlopen(url+path,timeout=10) as r: return r.read()
    try:
        assert b'Siddh' in get('/')
        for name,count in [('documents',180),('loci',272),('formulas',233),('examples',136),('ledger',6273),('calculators',48),('callables',220)]: assert len(json.loads(get('/api/'+name)))==count,name
        assert json.loads(get('/api/locus?id=LIL-176'))['tasks']
        assert json.loads(get('/api/search?q=495'))
        assert b'html' in get('/application/library/research/SANSKRIT_VERSES.md.html')
        for m in META:
            data=json.dumps({k:m[k] for k in ('id','args','kwargs')}).encode()
            req=Request(url+'/api/calculate',data=data,headers={'Content-Type':'application/json'})
            with urlopen(req,timeout=10) as r: assert 'result' in json.load(r),m['name']
        for path in ('/../etc/passwd','/api/nonexistent','/api/locus?id=LIL-999'):
            try: get(path); raise AssertionError('Unexpected success: '+path)
            except HTTPError as e: assert e.code in (403,404)
        print('PASS: application endpoints, 48 calculator examples, invalid-path and unknown-record checks')
    finally: srv.shutdown();srv.server_close();worker.join()
if __name__=='__main__':main()
