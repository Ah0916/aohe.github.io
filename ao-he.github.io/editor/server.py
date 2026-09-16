#!/usr/bin/env python3
"""Local-only website editor. Standard library; no installation required."""
import argparse, base64, hashlib, json, mimetypes, os, secrets, shutil, subprocess, tempfile, time, webbrowser
from pathlib import Path
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit, unquote
ROOT = Path(__file__).resolve().parent.parent
PAGES = ['index.html','research.html','publications.html','about.html','contact.html']
TOKEN = secrets.token_urlsafe(32)
BACKUPS = ROOT.parent / ('.' + ROOT.name + '-editor-backups')

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def backup(p):
    if not p.exists(): return
    folder = BACKUPS / (time.strftime('%Y%m%d-%H%M%S') + '-' + secrets.token_hex(3))
    target = folder / p.relative_to(ROOT)
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(p,target)
    return folder.name

def atomic(p,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(dir=p.parent,prefix='.editor-')
    try:
        with os.fdopen(fd,'wb') as f: f.write(data)
        os.replace(name,p)
    finally:
        if os.path.exists(name): os.unlink(name)

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def send(self,status,data,kind='application/json'):
        if isinstance(data,(dict,list)): data=json.dumps(data,ensure_ascii=False).encode()
        if isinstance(data,str): data=data.encode()
        self.send_response(status);self.send_header('Content-Type',kind)
        self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(data)
    def local(self):
        return self.headers.get('Host') == '127.0.0.1:'+str(self.server.server_port)
    def do_GET(self):
        if not self.local(): return self.send(403,{'error':'仅允许本机访问'})
        path=unquote(urlsplit(self.path).path)
        if path=='/editor/' or path=='/editor':
            return self.send(200,(ROOT/'editor/ui.html').read_text().replace('__TOKEN__',TOKEN),'text/html; charset=utf-8')
        if path.startswith('/api/'):
            if self.headers.get('X-Editor-Token')!=TOKEN:return self.send(403,{'error':'请重新打开编辑器'})
            if path=='/api/pages':return self.send(200,{'pages':[{'name':n,'hash':digest(ROOT/n)} for n in PAGES]})
            if path=='/api/backups':
                result=[]
                if BACKUPS.exists():
                    for folder in sorted(BACKUPS.iterdir(),reverse=True):
                        for f in folder.rglob('*'):
                            if f.is_file(): result.append({'id':str(f.relative_to(BACKUPS)),'file':str(f.relative_to(folder)),'time':folder.name})
                return self.send(200,result[:100])
            return self.send(404,{'error':'Not found'})
        if path=='/':path='/index.html'
        file=(ROOT/path.lstrip('/')).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file() or any(x.startswith('.') for x in file.relative_to(ROOT).parts) or file.relative_to(ROOT).parts[0]=='editor':
            return self.send(404,{'error':'Not found'})
        return self.send(200,file.read_bytes(),mimetypes.guess_type(str(file))[0] or 'application/octet-stream')
    def do_POST(self):
        origin='http://127.0.0.1:'+str(self.server.server_port)
        if not self.local() or self.headers.get('X-Editor-Token')!=TOKEN or self.headers.get('Origin') not in (None,origin):
            return self.send(403,{'error':'禁止外部访问'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if size>24*1024*1024:raise ValueError('文件过大（最多 16 MB）')
            data=json.loads(self.rfile.read(size));path=urlsplit(self.path).path
            if path=='/api/save':
                name=data['page']
                if name not in PAGES:raise ValueError('无效页面')
                p=ROOT/name
                if digest(p)!=data['hash']:return self.send(409,{'error':'文件已被其他程序修改。请先复制未保存内容，再重新打开此页，避免覆盖。'})
                html=data['html']
                if len(html)>2_000_000 or '<html' not in html.lower() or '</html>' not in html.lower():raise ValueError('页面内容无效')
                backup(p);atomic(p,html.encode());return self.send(200,{'hash':digest(p)})
            if path=='/api/upload':
                raw=base64.b64decode(data['data'],validate=True)
                if len(raw)>16*1024*1024:raise ValueError('文件不能超过 16 MB')
                if data['kind']=='cv':
                    if not raw.startswith(b'%PDF-'):raise ValueError('请选择 PDF 文件')
                    p=ROOT/'cv.pdf'
                elif data['kind']=='portrait':
                    if raw.startswith(b'\x89PNG\r\n\x1a\n'):ext='png'
                    elif raw.startswith(b'\xff\xd8\xff'):ext='jpg'
                    elif raw.startswith(b'RIFF') and raw[8:12]==b'WEBP':ext='webp'
                    else:raise ValueError('头像支持 PNG、JPG、WebP')
                    p=ROOT/'assets'/('portrait-'+secrets.token_hex(5)+'.'+ext)
                else:raise ValueError('无效文件类型')
                backup(p);atomic(p,raw);return self.send(200,{'path':str(p.relative_to(ROOT))})
            if path=='/api/restore':
                source=(BACKUPS/data['id']).resolve()
                if not source.is_relative_to(BACKUPS.resolve()) or not source.is_file():raise ValueError('备份不存在')
                relative=source.relative_to(BACKUPS.resolve())
                target=ROOT.joinpath(*relative.parts[1:]).resolve()
                if not target.is_relative_to(ROOT) or target.name not in PAGES+['cv.pdf']:raise ValueError('无效备份')
                backup(target);atomic(target,source.read_bytes());return self.send(200,{'ok':True})
            return self.send(404,{'error':'Not found'})
        except (ValueError,KeyError,TypeError) as e:return self.send(400,{'error':str(e)})
        except Exception:return self.send(500,{'error':'保存失败，请检查文件权限或磁盘空间'})

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8766);parser.add_argument('--no-browser',action='store_true');a=parser.parse_args()
    try:server=ThreadingHTTPServer(('127.0.0.1',a.port),Handler)
    except OSError:raise SystemExit('端口正在使用。请运行 python3 editor/server.py --port 8767')
    url=f'http://127.0.0.1:{a.port}/editor/'
    print('本地网站编辑器：'+url+'\n关闭此终端即可停止。',flush=True)
    if not a.no_browser:webbrowser.open(url)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
