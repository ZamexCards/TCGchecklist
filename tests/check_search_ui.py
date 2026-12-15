"""Run manually with Playwright, Chromium and a local HTTP server."""
from playwright.sync_api import sync_playwright
import os, sys
url = sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8125/zoeken.html'
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    for width,height in [(1366,850),(375,812)]:
        page = browser.new_page(viewport=dict(width=width,height=height))
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(url)
        page.wait_for_selector('.tile',timeout=10000)
        page.wait_for_function('document.querySelector(".tile img").naturalWidth > 0')
        page.screenshot(path=f'/tmp/ui{width}.png')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.click('#reset')
        assert '21.516' in page.inner_text('#status')
        page.click('#next')
        assert page.inner_text('#range').startswith('25')
        page.select_option('#game','pokemon-tcg-pocket')
        assert '2.480' in page.inner_text('#status')
        page.click('text=Ho-Oh CRI')
        page.click('[data-id="me04-010"]')
        page.select_option('#variant',index=1)
        assert page.locator('.shine').count()==1
        page.select_option('#variant',index=2)
        assert 'referentie' in page.inner_text('#note')
        assert page.locator('.shine').count()==0
        link = page.get_attribute('#link','href')
        page.goto(link)
        page.wait_for_selector('dialog[open]')
        assert 'referentie' in page.inner_text('#note')
        assert page.evaluate('document.querySelector("dialog").scrollWidth <= document.querySelector("dialog").clientWidth')
        page.click('#close')
        page.fill('#query','')
        page.click('summary')
        for field,value in [('set','PFD'),('number','234/091'),('name','Charizard ex')]:
            page.fill('#'+field,value)
        page.click('.primary')
        assert page.locator('.tile').count()==1
        page.click('[data-id="sv04.5-234"]')
        assert page.inner_text('#title')=='Charizard ex'
        page.keyboard.press('Escape')
        page.fill('#name','Pikachu')
        page.click('.primary')
        assert not page.locator('.tile').count()
        assert not errors, errors
        print(width,'OK')
        page.close()
