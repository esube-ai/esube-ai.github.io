#!/usr/bin/env python3
"""Builds esube.fyi with the vendored build-site kit (unmodified) plus this site's own blocks.
   python3 gen.py && python3 build.py            # writes dist/
"""
import json, os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.environ.get("BUILD_SITE_KIT", "/home/claude/kit")
sys.path.insert(0, os.path.join(KIT, "scripts"))
import build_site as bs, glass_kit
E, inline = bs.E, bs.inline

class EsubeSite(glass_kit.GlassSite):
    # ---- a list grouped by year, optionally drawn as a timeline ----
    def years(self, b):
        yrs = {}
        for it in b["items"]: yrs.setdefault(it["year"], []).append(it)
        keys = sorted([k for k in yrs if isinstance(k, int)], reverse=True) + [k for k in yrs if not isinstance(k, int)]
        h = '<div class="yrs%s">' % (" tline" if b.get("timeline") else "")
        for y in keys:
            h += '<div class="puby"><h3 class="sub2">%s</h3><div class="lst">' % E(str(y))
            for it in yrs[y]:
                links = it.get("links") or ([[it.get("link_label", "Open the source"), it["href"]]] if it.get("href") else [])
                sid = self.sheet(it["title"], {"text": it.get("text", ""), "facts": [["Where", it.get("where", it["meta"])], ["When", it.get("when", str(y))]], "links": links})
                h += '<button type="button" data-sheet="%d"><span>%s</span><span class="nums">%s</span><span>›</span></button>' % (sid, E(it["title"]), E(it["meta"]))
            h += "</div></div>"
        return h + "</div>"

    def pubs(self, b):
        h = super().pubs(b)
        if not b.get("timeline"): return h
        cut = h.index('<div class="puby">'); assert h.endswith("</div>")
        return h[:cut] + '<div class="yrs tline">' + h[cut:-6] + "</div></div>"

    def section(self, b):
        if not (b.get("collapsible") and b.get("title")): return super().section(b)
        h = '<details class="sec fold"%s open><summary><h2>%s</h2><span class="fchev" aria-hidden="true"></span></summary><div class="foldb">' % (' id="%s"' % E(b["id"]) if b.get("id") else "", E(b["title"]))
        if b.get("cap"): h += '<p class="cap">%s</p>' % inline(b["cap"])
        h += "".join(self.block(x) for x in b.get("blocks", []))
        if b.get("more"): h += '<p class="more"><button type="button" data-go="%s">%s <span aria-hidden="true">›</span></button></p>' % (E(b["more"]["go"]), E(b["more"]["text"]))
        return h + "</div></details>"

    def foldall(self, b):
        return '<p class="foldall"><button type="button" data-foldall data-open="Collapse all" data-shut="Expand all" aria-expanded="true">Collapse all</button></p>'

    def _go(self, it, cls, inner, extra=""):
        """Kit cards can also open a detail sheet, like the house cards."""
        if it.get("sheet") and not it.get("go") and not it.get("href"):
            return '<button type="button" class="%s" data-sheet="%d"%s>%s</button>' % (cls, self.sheet(it["title"], it["sheet"]), extra, inner)
        return super()._go(it, cls, inner, extra)

    # ---- every display and type control, at the bottom of the menu ----
    def sidebar(self):
        h = super().sidebar()
        def row(label, status, block, cls=""):
            return '<div class="gx-cell es-row%s"><div class="gx-cell-h"><span>%s</span><span class="gx-cell-s" aria-live="polite">%s</span></div><div class="es-rb">%s</div></div>' % (cls, E(label), E(status), self.block(block))
        seg = lambda name, label, items: {"type": "segmented", "well": True, "name": name, "label": label, "items": [{"label": x} for x in items]}
        ctl = ('<div class="gx-scap es-ctl" id="es-ctl" role="group" aria-label="Display and type"><p class="gx-sgt es-ct">Display and type</p>'
               + row("Theme", "", {"type": "daynight"}, " es-r2")
               + row("Colour", "Linen", seg("skin", "Colour skin", ["Linen", "Neon", "Acid", "Ember"]))
               + row("Graphics", "Auto", seg("gfx", "Graphics quality", ["Auto", "Full", "Light", "Basic"]))
               + row("Timelines", "Roomy", seg("density", "Timeline spacing", ["Roomy", "Compact"]))
               + row("Text size", "100%", {"type": "dial", "name": "textsize", "label": "Text size", "min": 85, "max": 125, "steps": 8, "value": 100, "unit": "%"}, " es-r2")
               + row("Sound", "Off", {"type": "sound", "label": "Ticks"}, " es-r2") + "</div>")
        gear = '<button type="button" class="gx-sit es-gear" data-tip="Display and type" aria-label="Open display and type controls">%s</button>' % self._sicon("gear")
        # the kit's glass switches join the rest of the display controls at the bottom of the menu
        m = re.search(r'<p class="gx-sgt">Glass</p><ul class="gx-sprefs">.*?</ul>', h, re.S); assert m
        h = h.replace(m.group(0), ""); ctl = ctl[:-6] + '<ul class="gx-sprefs es-prefs">' + m.group(0).split('<ul class="gx-sprefs">')[1] + "</div>"
        cut = '<div class="gx-scap gx-sfoot">'; assert h.count(cut) == 1
        return h.replace(cut, ctl + cut + gear)

    def uses_bench(self): return True

    def kit_js(self): return super().kit_js() + "\n" + open(os.path.join(HERE, "es.js"), encoding="utf-8").read()
    def kit_body(self): return "<script>window.ES_TITLE=%s</script>" % json.dumps(self.c.get("title_tag", self.c["title"])).replace("</", "<\\/") + super().kit_body()

    def build(self, out):
        super().build(out); c = self.c; p = os.path.join(out, "index.html"); h = open(p, encoding="utf-8").read()
        def rep(a, b):
            nonlocal h
            assert h.count(a) == 1, (h.count(a), a[:60]); h = h.replace(a, b)
        ld = json.dumps(c["jsonld"], ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        rep("<title>%s</title>" % E(c["title"]), "<title>%s</title>\n<meta name=\"robots\" content=\"index,follow,max-image-preview:large,max-snippet:-1\">\n<script type=\"application/ld+json\">%s</script>" % (E(c["title_tag"]), ld))
        rep('<meta property="og:site_name" content="%s">' % E(c["brand"]["word"] + c["brand"].get("accent_word", "")), '<meta property="og:site_name" content="%s">' % E(c["site_name"]))
        open(p, "w", encoding="utf-8").write(h)
        url = c["site_url"]
        open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>%s</loc><lastmod>%s</lastmod></url></urlset>\n' % (E(url), E(c["updated"])))
        for f in c.get("extra_files", []): shutil.copy(os.path.join(self.root, f), os.path.join(out, f))
        open(os.path.join(out, ".nojekyll"), "w").close(); open(os.path.join(out, "CNAME"), "w").write("esube.fyi\n")

if __name__ == "__main__":
    cfg = json.load(open(os.path.join(HERE, "site.json"), encoding="utf-8"))
    EsubeSite(cfg, HERE).build(os.path.join(HERE, "dist"))
