"""Recibe imagenes que manda la pestana de Gemini y las guarda en assets/.
Uso: python recibir.py (127.0.0.1:5571). La pestana de Gemini deja las imagenes en
el # de la direccion como {"/carpeta/nombre.jpg": dataURL} y navega aca; esta pagina las guarda."""
import re, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent / "assets"
class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "https://gemini.google.com")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")
    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()
    def do_GET(self):
        html = b"""<!doctype html><title>receptor</title><body><pre id=o>receptor</pre><script>
(async () => {
  let paquete; try { paquete = JSON.parse(decodeURIComponent(location.hash.slice(1))); } catch (e) { return; }
  history.replaceState(null, '', '/');
  const lineas = [];
  for (const [ruta, dataurl] of Object.entries(paquete)) {
    const blob = await (await fetch(dataurl)).blob();
    const r = await fetch(ruta, {method:'POST', body:blob});
    lineas.push(ruta + ' ' + r.status + ' ' + blob.size);
  }
  document.getElementById('o').textContent = lineas.join('\\n');
  document.title = 'guardado ' + lineas.length;
})();
</script>"""
        self.send_response(200); self.send_header("Content-Type","text/html"); self.end_headers(); self.wfile.write(html)
    def do_POST(self):
        if not re.fullmatch(r"/[a-z0-9_]+/[a-z0-9_]+\.(png|jpg)", self.path):
            self.send_response(400); self.end_headers(); return
        n = int(self.headers.get("Content-Length", 0))
        dest = RAIZ / self.path.lstrip("/")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(self.rfile.read(n))
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b"ok")
        print("guardado", dest, n, flush=True)
HTTPServer(("127.0.0.1", 5571), H).serve_forever()
