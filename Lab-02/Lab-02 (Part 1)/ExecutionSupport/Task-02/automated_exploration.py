"""Automated equivalent of Lab 02's manual exploration on a local snapshot.

This support program produces actual observed browser evidence. It is not the
original interactive Task 2 script. Invoke through the documented local-demo
runner so the external target is explicitly mapped to the unchanged snapshot.
No expected fault is treated as observed unless the browser evidence confirms it.
"""
from datetime import datetime, timezone
import csv
import json
from pathlib import Path
from statistics import median
from time import perf_counter

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

LAB = Path(__file__).resolve().parents[2]
RESULTS = LAB / 'Output' / 'results'
SCREENSHOTS = LAB / 'Output' / 'screenshots'
STAMP = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
CSV_PATH = RESULTS / f'raw_observations_local_demo_{STAMP}.csv'
DETAILS_PATH = RESULTS / f'exploration_details_local_demo_{STAMP}.json'
FIELDS = ['ID', 'Account', 'Area', 'Observation', 'Expected Result', 'Steps to Reproduce', 'Evidence']
ROWS = []
DETAILS = {
    'execution_mode': 'Automated equivalent of manual exploration on local SauceDemo snapshot',
    'not_a_live_site_test': True,
    'classification_status': 'Raw observations only; severity and priority require proposed judgments.',
    'observations': [],
}


def create_driver():
    options = webdriver.ChromeOptions()
    options.page_load_strategy = 'eager'
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1440, 1400)
    return driver


def click(driver, testid):
    element = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.CSS_SELECTOR, f'[data-test="{testid}"]')))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
    element.click()


def heading(driver, expected):
    WebDriverWait(driver, 15).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, '[data-test="title"]'), expected))
    actual = driver.find_element(By.CSS_SELECTOR, '[data-test="title"]').text
    assert actual == expected, (actual, expected)


def login(driver, account):
    driver.get('https://www.saucedemo.com/')
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, 'user-name'))).send_keys(account)
    driver.find_element(By.CSS_SELECTOR, '[data-test="password"]').send_keys('secret_sauce')
    started = perf_counter()
    click(driver, 'login-button')
    heading(driver, 'Products')
    elapsed = perf_counter() - started
    assert driver.current_url.startswith('http://127.0.0.1:'), 'This support run must use the explicit local snapshot map.'
    return elapsed


def inventory(driver):
    rows = driver.find_elements(By.CSS_SELECTOR, '[data-test="inventory-item"]')
    return [{
        'name': row.find_element(By.CSS_SELECTOR, '[data-test="inventory-item-name"]').text,
        'price': float(row.find_element(By.CSS_SELECTOR, '[data-test="inventory-item-price"]').text.replace('$', '')),
    } for row in rows]


def badge(driver):
    elements = driver.find_elements(By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')
    return int(elements[0].text) if elements else 0


def await_badge(driver, expected):
    try:
        WebDriverWait(driver, 2).until(lambda d: badge(d) == expected)
    except TimeoutException:
        pass  # Record the actually observed state rather than inventing success.
    return badge(driver)


def save():
    RESULTS.mkdir(parents=True, exist_ok=True)
    with CSV_PATH.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(ROWS)
    DETAILS_PATH.write_text(json.dumps(DETAILS, indent=2), encoding='utf-8')


def record(driver, account, area, observation, expected, steps, facts):
    number = len(ROWS) + 1
    identifier = f'OBS_{number:02d}'
    screenshot = SCREENSHOTS / f'exploration_{identifier}_{STAMP}.png'
    assert driver.save_screenshot(str(screenshot)), 'Screenshot capture failed.'
    row = dict(zip(FIELDS, [identifier, account, area, observation, expected, steps, screenshot.relative_to(LAB).as_posix()]))
    ROWS.append(row)
    DETAILS['observations'].append({'id': identifier, 'facts': facts, 'actual_url': driver.current_url, 'evidence': row['Evidence']})
    save()
    print(f'{identifier} | {account} | {area}\n{observation}\nEvidence: {row["Evidence"]}\n', flush=True)


def main():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    print('LOCAL SNAPSHOT: automated equivalent of manual exploration; not a live-site run.', flush=True)
    timings = {}
    for account in ['standard_user', 'performance_glitch_user']:
        samples = []
        for trial in range(3):
            driver = create_driver()
            try:
                elapsed = login(driver, account)
                samples.append(elapsed)
                print(f'{account} trial {trial + 1}: {elapsed:.3f} seconds (login click to Products)', flush=True)
                if trial == 2:
                    text = f'Login-to-Products times in three fresh sessions: {[round(x, 3) for x in samples]} seconds; median {median(samples):.3f} seconds.'
                    if account == 'performance_glitch_user':
                        text += f' Standard-user median was {median(timings["standard_user"]):.3f} seconds; median difference {median(samples)-median(timings["standard_user"]):.3f} seconds. No numeric SLA was supplied.'
                    record(driver, account, 'Login / Products load time', text,
                           'Compare reproducible relative delay under similar conditions; a numeric SLA is not supplied.',
                           f'1. Start a fresh browser. 2. Open the local SauceDemo snapshot. 3. Log in as {account}. 4. Measure login click to visible Products. 5. Repeat three times.',
                           {'samples_seconds': samples, 'median_seconds': median(samples), 'sample_count': 3})
            finally:
                driver.quit()
        timings[account] = samples
    DETAILS['timings'] = timings
    driver = create_driver()
    try:
        login(driver, 'problem_user')
        WebDriverWait(driver, 15).until(lambda d: d.execute_script("return [...document.querySelectorAll('.inventory_item img')].length === 6 && [...document.querySelectorAll('.inventory_item img')].every(i => i.complete && i.naturalWidth > 0)"))
        images = driver.execute_script("return [...document.querySelectorAll('.inventory_item img')].map(i => ({alt:i.alt,src:i.currentSrc,complete:i.complete,naturalWidth:i.naturalWidth,naturalHeight:i.naturalHeight}))")
        paths = [Path(item['src']).name for item in images]
        record(driver, 'problem_user', 'Product images',
               f'{len(images)} product images loaded successfully (naturalWidth > 0). Their distinct product labels all reference {len(set(paths))} image file(s): {sorted(set(paths))}.',
               'Each product image should correspond to its named product.',
               '1. Log in as problem_user. 2. Wait for all inventory images to load. 3. Compare product labels, image sources, and visible pictures.',
               {'images': images, 'distinct_image_files': sorted(set(paths))})
        for sort_value, sort_title, key, reverse in [('za', 'Name Z to A', 'name', True), ('lohi', 'Price low to high', 'price', False), ('hilo', 'Price high to low', 'price', True)]:
            before = inventory(driver)
            Select(driver.find_element(By.CSS_SELECTOR, '[data-test="product-sort-container"]')).select_by_value(sort_value)
            expected_order = sorted([item[key] for item in before], reverse=reverse)
            try:
                WebDriverWait(driver, 1).until(lambda d: [item[key] for item in inventory(d)] == expected_order)
            except TimeoutException:
                pass
            after = inventory(driver)
            actual_order = [item[key] for item in after]
            selected_value = Select(driver.find_element(By.CSS_SELECTOR, '[data-test="product-sort-container"]')).first_selected_option.get_attribute('value')
            record(driver, 'problem_user', 'Sorting - ' + sort_title,
                   f'After choosing {sort_title}, observed order was {actual_order}; expected sorted order {expected_order}. Order matched expectation: {actual_order == expected_order}. Selected control value: {selected_value}.',
                   f'Products should be reordered by {sort_title}.',
                   f'1. Log in as problem_user. 2. Record the inventory order. 3. Select {sort_title}. 4. Compare the observed order with the requested order.',
                   {'before': before, 'after': after, 'expected_order': expected_order, 'actual_order': actual_order, 'matched': actual_order == expected_order, 'selected_value': selected_value})
        before = badge(driver)
        click(driver, 'add-to-cart-sauce-labs-bolt-t-shirt')
        after = await_badge(driver, before + 1)
        button_label = driver.find_element(By.CSS_SELECTOR, '[data-test="add-to-cart-sauce-labs-bolt-t-shirt"]').text if driver.find_elements(By.CSS_SELECTOR, '[data-test="add-to-cart-sauce-labs-bolt-t-shirt"]') else 'Button changed'
        record(driver, 'problem_user', 'Cart addition',
               f'Clicked Add to cart for Sauce Labs Bolt T-Shirt. Badge count before={before}, after={after}; button text after click={button_label!r}.',
               'Adding a product should increase the cart count by one and expose a Remove action.',
               '1. Log in as problem_user with an empty cart. 2. Click Add to cart for Sauce Labs Bolt T-Shirt. 3. Wait and inspect the badge and button.',
               {'before': before, 'after': after, 'button_text': button_label, 'expected_after': before + 1})
        before = badge(driver)
        click(driver, 'add-to-cart-sauce-labs-backpack')
        after = await_badge(driver, before + 1)
        record(driver, 'problem_user', 'Cart addition control',
               f'Clicked Add to cart for Sauce Labs Backpack. Badge count before={before}, after={after}; expected {before + 1}.',
               'Adding the Backpack should increase the cart count by one.',
               '1. On Products, click Add to cart for Sauce Labs Backpack. 2. Inspect the cart badge.',
               {'before': before, 'after': after, 'expected_after': before + 1})
        before = badge(driver)
        click(driver, 'remove-sauce-labs-backpack')
        after = await_badge(driver, before - 1)
        record(driver, 'problem_user', 'Inventory removal',
               f'Clicked Remove for Sauce Labs Backpack on the Products page. Badge count before={before}, after={after}; expected {before - 1}.',
               'Removing the only cart item should clear the badge and offer Add to cart again.',
               '1. Add Sauce Labs Backpack. 2. Click its Remove button on Products. 3. Inspect the cart badge and button.',
               {'before': before, 'after': after, 'expected_after': before - 1})
        click(driver, 'item-4-title-link')
        actual_name = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-test="inventory-item-name"]'))).text
        record(driver, 'problem_user', 'Product details navigation',
               f'Clicked Sauce Labs Backpack on the Products page; the details page displayed {actual_name!r}, at path/query {driver.current_url.split("/inventory-item.html")[-1]!r}.',
               'The details page should display Sauce Labs Backpack, the product that was clicked.',
               '1. Log in as problem_user. 2. Click the Sauce Labs Backpack title. 3. Read the displayed product name and URL.',
               {'clicked_name': 'Sauce Labs Backpack', 'displayed_name': actual_name, 'actual_url': driver.current_url})
        click(driver, 'shopping-cart-link')
        heading(driver, 'Your Cart')
        before = badge(driver)
        click(driver, 'remove-sauce-labs-backpack')
        after = await_badge(driver, 0)
        remaining = driver.find_elements(By.CSS_SELECTOR, '[data-test="inventory-item"]')
        record(driver, 'problem_user', 'Cart-screen removal control',
               f'Remove on the Cart screen changed badge count from {before} to {after}; {len(remaining)} cart rows remain.',
               'Removing the only cart item on the Cart screen should empty the cart.',
               '1. Open the cart containing the Backpack. 2. Click Remove on the Cart screen. 3. Inspect the cart rows and badge.',
               {'before': before, 'after': after, 'remaining_rows': len(remaining)})
        click(driver, 'continue-shopping')
        heading(driver, 'Products')
        click(driver, 'add-to-cart-sauce-labs-backpack')
        assert await_badge(driver, 1) == 1
        click(driver, 'shopping-cart-link')
        click(driver, 'checkout')
        heading(driver, 'Checkout: Your Information')
        driver.find_element(By.ID, 'first-name').send_keys('Sample')
        driver.find_element(By.ID, 'last-name').send_keys('Student')
        driver.find_element(By.ID, 'postal-code').send_keys('12345')
        values = {key: driver.find_element(By.ID, key).get_property('value') for key in ['first-name', 'last-name', 'postal-code']}
        click(driver, 'continue')
        error_nodes = driver.find_elements(By.CSS_SELECTOR, '[data-test="error"]')
        error_text = error_nodes[0].text if error_nodes else ''
        record(driver, 'problem_user', 'Checkout last-name entry',
               f'After typing first name Sample and last name Student, actual field values were {values}. Clicking Continue displayed {error_text!r}.',
               'Typing Last Name should retain the supplied first name, populate the last name, and allow valid checkout details to continue.',
               '1. Add Backpack and open Checkout. 2. Type Sample in First Name. 3. Type Student in Last Name. 4. Type 12345 in Postal Code. 5. Inspect both name values and click Continue.',
               {'typed': {'first-name': 'Sample', 'last-name': 'Student', 'postal-code': '12345'}, 'actual_values': values, 'validation_error': error_text})
    finally:
        driver.quit()
        save()
    print('Raw observations saved:', CSV_PATH)
    print('Structured actual browser evidence:', DETAILS_PATH)
    print('Observation count:', len(ROWS))


if __name__ == '__main__':
    main()
