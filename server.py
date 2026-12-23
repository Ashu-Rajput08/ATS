from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json, base64, webbrowser, threading
from resume_parser import extract_text
from scorer import infer_skills, score_resume
ROOT=Path(__file__).resolve().parent
class Handler(BaseHTTPRequestHandler):
    def reply(self,data,status=200,kind='application/json'):
        if not isinstance(data,bytes): data=json.dumps(data).encode()
        self.send_response(status); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=='/': self.reply((ROOT/'index.html').read_bytes(),kind='text/html; charset=utf-8')
        elif self.path=='/jobs': self.reply(json.loads((ROOT/'jobs.json').read_text()))
        else: self.reply({'error':'Not found'},404)
    def do_POST(self):
        try:
            n=int(self.headers.get('Content-Length',0))
            if n>15_000_000: raise ValueError('File too large (maximum 10 MB).')
            d=json.loads(self.rfile.read(n)); text=extract_text(base64.b64decode(d['file'],validate=True),d['name'])
            if self.path=='/parse':
                if not d['name'].lower().endswith('.pdf'): raise ValueError('Upload a PDF job posting.')
                r,p=infer_skills(text); self.reply({'job_description':text,'required_skills':r,'preferred_skills':p,'education':[]})
            elif self.path=='/score': self.reply(score_resume(text,d['job']))
            else: self.reply({'error':'Not found'},404)
        except Exception as e: self.reply({'error':str(e)},400)
if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',8501),Handler)
    print('Open http://127.0.0.1:8501 — Ctrl+C to stop')
    threading.Timer(1,lambda:webbrowser.open('http://127.0.0.1:8501')).start()
    server.serve_forever()
