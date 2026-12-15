"""Measure local browser startup and query-to-render time, excluding image downloads."""
import os
from playwright.sync_api import sync_playwright
from statistics import median

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'), args=['--no-sandbox'])
    for width,rate in [(1366,1),(375,4)]:
        page = browser.new_page(viewport=dict(width=width,height=820))
        session = page.context.new_cdp_session(page)
        session.send('Emulation.setCPUThrottlingRate',{'rate':rate})
        page.add_init_script('''new MutationObserver((_,observer)=>{
          if(document.querySelector('.tile')) {
            window.readyAt=performance.now()
            observer.disconnect()
          }
        }).observe(document,{subtree:true,childList:true})''')
        page.goto('http://127.0.0.1:8125/zoeken.html')
        page.wait_for_selector('.tile')
        times = page.evaluate('''async () => {
          const queries = ['BRS','017','Charizard','BRS 017','Charizard V BRS',
           'Charizard V 017','PFD 234 Charizard ex','BRS 017 Pikachu','TG01 BRS','Pikachu']
          const times = []
          const input = document.querySelector('#query')
          const form = document.querySelector('form')
          const frame = () => new Promise(resolve=>requestAnimationFrame(resolve))
          for (let i=0; i<60; i++) {
            await frame()
            input.value = queries[i%queries.length]
            const start = performance.now()
            form.requestSubmit()
            await frame()
            if(i>=10) times.push(performance.now()-start)
          }
          return times
        }''')
        print(width, 'CPU',rate,'ready',round(page.evaluate('readyAt')), 'median',round(median(times),1),
              'p95',round(sorted(times)[47],1),'max',round(max(times),1),flush=True)
        page.close()
