from playwright.sync_api import sync_playwright
import pathlib, json, re
url = pathlib.Path('index.html').resolve().as_uri()
out = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in (375, 1280):
        pg = b.new_page(viewport={'width':w,'height':800}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(url)
        res = {}
        for l in ['kk','ru','en']:
            pg.click(f'[data-testid="lang-{l}"]')
            res[l] = {'lang': pg.evaluate('document.documentElement.lang'), 'title': pg.title(),
                'empty_i18n': pg.evaluate('[...document.querySelectorAll("[data-i18n]")].filter(e=>!e.textContent.trim()).length'),
                'hscroll': pg.evaluate('document.documentElement.scrollWidth > window.innerWidth'),
                'pressed': pg.evaluate('[...document.querySelectorAll(".lang-switch button")].filter(b=>b.getAttribute("aria-pressed")=="true").map(b=>b.dataset.lang)')}
        pg.click('[data-testid="lang-kk"]'); pg.reload()
        res['remember_kk_after_reload'] = pg.evaluate('document.documentElement.lang')
        res['errors']=errs
        out[w]=res
    pg = b.new_page(viewport={'width':375,'height':800}); pg.goto(url)
    out['sections'] = pg.evaluate('[...document.querySelectorAll("[data-section]")].map(e=>e.dataset.section)')
    out['imgs_no_alt'] = pg.evaluate('[...document.images].filter(i=>!i.alt).length')
    out['hrefs'] = pg.evaluate('[...document.querySelectorAll("a[href]")].map(a=>a.getAttribute("href")).filter(h=>!h.startsWith("#"))')
    out['http_insecure'] = pg.evaluate('document.documentElement.outerHTML.includes("http://")')
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))