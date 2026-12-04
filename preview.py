"""Local preview: run `python preview.py`, then open http://localhost:8000"""
import http.server, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, "scripts/build.py"], check=True)
print("Preview at http://localhost:8000 (press Ctrl+C to stop)")
http.server.ThreadingHTTPServer(("", 8000), http.server.SimpleHTTPRequestHandler).serve_forever()
