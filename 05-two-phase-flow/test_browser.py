from pathlib import Path
import os
from playwright.sync_api import sync_playwright

def test():
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1200,'height':1000},accept_downloads=True)
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.set_content(Path(__file__).with_name('index.html').read_text(encoding='utf-8'),wait_until='load')
        assert page.locator('#tests').inner_text()=='5/5 verification checks passed',page.locator('#testlist').inner_text()
        assert page.locator('#error').inner_text()==''
        assert page.locator('#metrics .metric').count()>=3
        page.locator('#play').click(); page.wait_for_timeout(250)
        assert int(page.locator('#slider').input_value())>0
        page.locator('#play').click()
        page.locator('#slider').evaluate("el=>{el.value=750;el.dispatchEvent(new Event('input'))}")
        assert page.locator('#slider').input_value()=='750'
        page.locator('#apply').click(); assert page.locator('#error').inner_text()==''
        # Independently verify invalid input rejection and successful recovery.
        first=page.locator('input[data-param][type=number]').first
        if page.locator('input[data-param][type=number]').count():
            value=first.input_value(); first.fill(''); page.locator('#apply').click()
            assert page.locator('#error').inner_text()
            first.fill(value); page.locator('#apply').click()
            assert not page.locator('#error').inner_text()
        elif page.locator('textarea[data-param]').count():
            first=page.locator('textarea[data-param]').first; value=first.input_value()
            first.fill('invalid'); page.locator('#apply').click(); assert page.locator('#error').inner_text()
            first.fill(value); page.locator('#apply').click(); assert not page.locator('#error').inner_text()
        page.locator('#reset').click(); assert page.locator('#slider').input_value()=='0'
        page.locator('#slider').evaluate("el=>{el.value=850;el.dispatchEvent(new Event('input'))}")
        with page.expect_download() as info: page.locator('#csv').click()
        assert info.value.suggested_filename=='results.csv'
        assert Path(info.value.path()).stat().st_size>30
        page.screenshot(path=str(Path(__file__).with_name('preview.jpg')),full_page=True,quality=78,type='jpeg')
        page.locator('.panel').nth(1).screenshot(path=str(Path(__file__).with_name('results.jpg')),quality=82,type='jpeg')
        page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(100)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
        assert not errors,errors
        browser.close()
if __name__=='__main__':test();print('PASS: 5 mathematical checks and browser interactions')
