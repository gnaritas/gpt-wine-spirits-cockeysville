#!/usr/bin/env python3
"""Measure the vision-flagged items on the live mobile layout (390px) before adjudicating."""
import json
from playwright.sync_api import sync_playwright

CODE = r'''
() => {
  const out = {};
  const brand = document.querySelector('.brand');
  const em = document.querySelector('.brand em');
  if (brand && em) {
    const br = brand.getBoundingClientRect(), er = em.getBoundingClientRect();
    out.header = {brand_h: Math.round(br.height), em_center: Math.round(er.top + er.height/2), brand_center: Math.round(br.top + br.height/2), em_offset: Math.round((er.top + er.height/2) - (br.top + br.height/2)), em_font: getComputedStyle(em).fontSize};
  }
  const nav = document.querySelector('.top nav');
  if (nav) {
    out.nav = [...nav.children].map(k => {const r = k.getBoundingClientRect(); return {t: k.textContent.trim().slice(0,14), left: Math.round(r.left), right: Math.round(r.right), h: Math.round(r.height)};});
    out.nav_gap = getComputedStyle(nav).gap;
  }
  out.btns = [...document.querySelectorAll('.btn')].map(b => {const r = b.getBoundingClientRect(); return {t: b.textContent.trim().slice(0,22), h: Math.round(r.height*10)/10, top: Math.round(r.top)};});
  const fine = document.querySelector('.fine');
  const foot = document.querySelector('.footline');
  if (fine) out.fine = {color: getComputedStyle(fine).color, bg: getComputedStyle(foot).backgroundColor, fs: getComputedStyle(fine).fontSize};
  out.cards = [...document.querySelectorAll('.card')].map(c => {const r = c.getBoundingClientRect(); const last = c.querySelector('p:last-child'); const lr = last ? last.getBoundingClientRect() : null; return {h: Math.round(r.height), lastP_bottom_gap: lr ? Math.round(r.bottom - lr.bottom) : null};});
  return JSON.stringify(out);
}
'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", headless=True)
    for page in ['/what-we-carry', '/wine-spirits-cockeysville', '/']:
        pg = b.new_page(viewport={"width": 390, "height": 844})
        pg.goto("https://gpt-wine-spirits-cockeysville-demo.up.railway.app" + page, wait_until="networkidle")
        pg.wait_for_timeout(400)
        res = pg.evaluate(CODE)
        print('====', page)
        print(json.dumps(json.loads(res), indent=1))
        pg.close()
    b.close()
