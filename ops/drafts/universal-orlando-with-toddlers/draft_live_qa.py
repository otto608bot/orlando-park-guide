import sys, json, html as htmllib, http.server, threading, urllib.request, urllib.error
sys.path.insert(0, "scripts")
import live_blog_qa as lbq

doc = json.load(open("/workspace/pyp-wt-2026-12-28/ops/drafts/universal-orlando-with-toddlers/sanity-doc.json"))
slug = doc["slug"]["current"] if isinstance(doc.get("slug"), dict) else doc.get("slug", "")

parts = ["<html><body><main>", f"<h1>{htmllib.escape(doc.get('title', ''))}</h1>"]
in_list = None
for b in doc.get("body", []):
    if b.get("_type") != "block":
        continue
    marks_map = {m["_key"]: m for m in b.get("markDefs", [])}
    inner = []
    for c in b.get("children", []):
        txt = htmllib.escape(c.get("text", ""))
        for mk in c.get("marks", []):
            if mk == "strong":
                txt = f"<strong>{txt}</strong>"
            elif mk == "em":
                txt = f"<em>{txt}</em>"
            elif mk in marks_map and marks_map[mk].get("_type") == "link":
                href = htmllib.escape(marks_map[mk].get("href", ""), quote=True)
                txt = f'<a href="{href}">{txt}</a>'
        inner.append(txt)
    content = "".join(inner)
    li = b.get("listItem")
    if li:
        tag = "ol" if li == "number" else "ul"
        if in_list != tag:
            if in_list: parts.append(f"</{in_list}>")
            parts.append(f"<{tag}>")
            in_list = tag
        parts.append(f"<li>{content}</li>")
    else:
        if in_list:
            parts.append(f"</{in_list}>")
            in_list = None
        st = b.get("style", "normal")
        parts.append(f"<{st}>{content}</{st}>" if st in ("h2", "h3", "h4") else f"<p>{content}</p>")
if in_list:
    parts.append(f"</{in_list}>")
parts.append("</main></body></html>")
rendered = "\n".join(parts)

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == f"/blog/{slug}/":
            data = rendered.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        # Proxy internal links to live planyourpark.com so dead_internal_link checks real prod URLs
        req = urllib.request.Request("https://planyourpark.com" + self.path, headers={"User-Agent": "PlanYourPark-LiveBlogQA/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                self.send_response(r.status)
                self.end_headers()
        except urllib.error.HTTPError as e:
            self.send_response(e.code)
            self.end_headers()
        except Exception:
            self.send_response(502)
            self.end_headers()
    def do_HEAD(self):
        self.do_GET()
    def log_message(self, *args): pass

srv = http.server.HTTPServer(("127.0.0.1", 0), H)
port = srv.server_address[1]
t = threading.Thread(target=srv.serve_forever, daemon=True)
t.start()
try:
    findings = lbq.analyze_slug(f"http://127.0.0.1:{port}", slug)
finally:
    srv.shutdown()

print(f"Draft live_blog_qa.analyze_slug({slug}): {len(findings)} findings")
for f in findings:
    print(f"  [{f.severity}] {f.code}: {f.message} | {f.detail}")
