import re,io,functools,threading,http.server
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
D=Path(__file__).parent.parent
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8766),functools.partial(H,directory=str(D)))
threading.Thread(target=s.serve_forever,daemon=True).start()
ids={f.name:set(re.findall(r'id="([^"]+)"',f.read_text())) for f in D.glob("*.html")}
for f in D.glob("*.html"):
    for u in re.findall(r'href="([^"]+)"',f.read_text()):
        if re.match(r"(https?|tel|mailto):",u): continue
        path,_,a=u.partition("#"); path=path.split("?")[0] or f.name
        assert (D/path).exists() and (not a or a in ids[path]),(f.name,u)
print("liens internes et ancres OK")
b_=io.BytesIO(); Image.new("RGB",(800,600),(70,110,160)).save(b_,"JPEG")
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    for w in (360,1280):
        g=b.new_page(viewport={"width":w,"height":800})
        g.on("pageerror",lambda e:errs.append(str(e))); g.on("console",lambda m:m.type=="error" and "Content Security" in m.text and errs.append(m.text))
        g.route(re.compile(r"wikimedia"),lambda r:r.fulfill(body=b_.getvalue(),content_type="image/jpeg")); g.route(re.compile(r"fonts\.g"),lambda r:r.fulfill(body="",content_type="text/css"))
        B="http://127.0.0.1:8766/"
        for f in sorted(D.glob("*.html")):
            g.goto(B+f.name); o=g.evaluate("document.documentElement.scrollWidth-innerWidth"); assert o<=0,(f.name,w,o)
            if f.stem in("index","contact"):
                g.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'));document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_load_state("networkidle"); g.wait_for_timeout(700)
                g.screenshot(path=f"/tmp/g-{f.stem}-{w}.png",full_page=True)
        g.goto(B+"index.html")
        if w==360: g.click(".burger"); assert g.is_visible("#menu a")
        g.select_option("#qs","Billetterie aérienne"); g.fill("#qd","Belgique"); g.click("#quick button"); g.wait_for_url("**/contact.html*")
        assert g.input_value("#service")=="Billetterie aérienne" and g.input_value("#destination")=="Belgique"
        g.select_option("#service",""); g.click("#contact-form button"); assert g.locator(".err:not(:empty)").count()==5
        for k,v in (("nom","Jean Test"),("email","a@b.cd"),("telephone","+243 810000000"),("message","Je souhaite préparer un voyage.")): g.fill("#"+k,v)
        g.select_option("#service","Réservation d’hôtels"); g.click("#contact-form button")
        assert g.get_attribute(".result a","href").startswith("https://wa.me/243988589349?text=")
        g.goto(B+"services.html"); g.click("#visa .btn.navy"); assert g.input_value("#service")=="Assistance visa et passeport"
        print(w,"menu, recherche rapide, formulaire OK")
    assert not errs,errs
s.shutdown()
