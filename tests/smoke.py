"""Run with Python Playwright and Chromium. No live spreadsheet required."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT / 'index.html').as_uri()
CLUES = '"https://example.org/a,b",https://example.org/b,https://example.org/c,https://example.org/d'
CSV = '\r\n'.join([
    'Word,Image1,Image2,Image3,Image4',
    'TREE,' + CLUES + ',"A leafy, green plant"',
    'BOOK,' + CLUES,
    'MISS,https://example.org/one',
    'BAD,javascript:void(0),b,c,d',
    'ABCDEFGHIJKLMNOPQ,' + CLUES,
    '', ''
])


def check(browser):
    page = browser.new_page()
    page.set_default_timeout(4000)
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.route('https://example.org/**', lambda route: route.fulfill(path=ROOT / 'background.jpg'))
    sheet = 'https://docs.google.com/**'
    page.route(sheet, lambda route: route.fulfill(status=503, headers={'Access-Control-Allow-Origin': '*'}))
    page.goto(URL)
    page.wait_for_selector('#retry')
    page.unroute(sheet)
    page.route(sheet, lambda route: route.fulfill(
        body=CSV, content_type='text/csv', headers={'Access-Control-Allow-Origin': '*'}))
    click = page.click
    find = page.locator
    click('#retry')
    page.wait_for_selector('.letter-box')
    assert find('.level-button').count() == 3
    assert find('.tray-letter').count() == 16
    assert find('.clue img').first.get_attribute('alt') == 'A leafy, green plant'
    assert find('.clue img').first.get_attribute('src').endswith('/a,b')
    inputs = find('.letter-box')
    second_e = find('.tray-letter').filter(has_text='E').nth(1)
    second_e.click()
    assert second_e.is_disabled()
    assert find('.feedback').nth(1).text_content() == ''
    inputs.first.fill('')
    assert second_e.is_enabled()
    inputs.first.fill('t')
    click('#shuffle')
    for letter in 'REE':
        find('.tray-letter:enabled').filter(has_text=letter).first.click()
    assert find('#badge').is_visible()
    assert find('#progress').text_content() == 'Completed: 1/3'
    inputs.last.fill('A')
    assert find('#badge').is_hidden()
    assert find('.tray-letter:enabled').filter(has_text='E').count() == 1
    click('#reset')
    assert find('.tray-letter:disabled').count() == 0
    assert find('#progress').text_content() == 'Completed: 1/3'
    find('.level-button').nth(1).click()
    find('.tray-letter').filter(has_text='B').first.press('Enter')
    assert inputs.first.input_value() == 'B'
    find('.level-button').last.click()
    assert find('.tray-letter').count() == 17
    for width, height in [(320, 568), (375, 812), (667, 375), (768, 1024), (1366, 768)]:
        page.set_viewport_size(dict(width=width, height=height))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
    page.route('https://example.org/**', lambda route: route.abort())
    find('.level-button').nth(1).click()
    page.wait_for_selector('text=Picture 2 unavailable')
    assert not errors, errors
    print('Browser checks passed')


if __name__ == '__main__':
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        check(browser)
        browser.close()
