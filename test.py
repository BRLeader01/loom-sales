import os
from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
root=Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    for width in (360,1280):
        p=browser.new_page(viewport={'width':width,'height':820})
        p.goto((root/'index.html').as_uri())
        assert p.inner_text('#count')=='192 matching rows'
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.select_option('#month','2026-03')
        assert p.inner_text('#count')=='16 matching rows'
        p.select_option('#product','Denim')
        assert 0<p.locator('tbody tr').count()<16
        p.click('#reset')
        def upload(body):
            p.set_input_files('#file',dict(name='test.csv',mimeType='text/csv',buffer=('Date,Invoice,Product,Qty,Cost,Price\n'+body).encode()))
        upload('2026-02-28,A,"Coat, long",2,100.25,125.25\n2026-03-01,B,Hat,1,20,10')
        assert '₹260.5' in p.inner_text('#stats') and '₹40' in p.inner_text('#stats')
        p.fill('#query','coat')
        assert '₹50' in p.inner_text('#stats')
        with p.expect_download() as dl:
            p.click('#save')
        p.set_input_files('#file',dl.value.path())
        assert p.inner_text('#count')=='1 matching rows' and 'Coat, long' in p.inner_text('#rows')
        for bad in ['2026-02-30,A,X,1,2,3','2026-01-01,=cmd,X,1,1,1','2026-01-01,A,X,-2,0,0']:
            upload(bad)
            assert 'failed' in p.inner_text('#msg') and '₹50' in p.inner_text('#stats')
        upload('2026-01-01,A,X,2,5,0')
        assert '—' in p.inner_text('#stats') and '₹-10' in p.inner_text('#stats')
        p.click('#demo')
        with p.expect_download() as sample:
            p.locator('summary').click()
            p.click('#template')
        assert len(sample.value.path().read_text().splitlines())==193
        print(width,'passed')
        p.close()
    browser.close()
