"""本地预览：python preview.py  然后打开 http://localhost:8000"""
import http.server, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, "scripts/build.py"], check=True)
print("打开 http://localhost:8000 预览，按 Ctrl+C 结束")
http.server.ThreadingHTTPServer(("", 8000), http.server.SimpleHTTPRequestHandler).serve_forever()
