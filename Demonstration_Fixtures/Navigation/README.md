# Local navigation and screenshot fixtures

These three generated teaching pages support actual local Selenium execution when external targets are unavailable. They are visibly marked **LOCAL DEMONSTRATION** and are not snapshots or imitations of live Google, Wikipedia, Python.org, or Selenium websites.

- `home.html`: title `Lab Practice - Home`.
- `python.html`: title `Lab Practice - Python`.
- `selenium.html`: title `Lab Practice - Selenium`.

Each contains a semantic `header.main-header`, a clearly labeled `LOCAL DEMO` mark with `id="hplogo"`, and working links to all three local pages. The familiar locator is only a compatibility hook for the extracted element-screenshot example; the displayed mark is not a Google logo.

The wrapper must record each original requested URL and the corresponding local file URI. Scripts retain their source URLs; mapping occurs only in the execution harness. Classify these runs as actual Selenium execution against generated local fixtures, with results limited to local browser mechanics.

The original Lab 06 Exercise 3 asserts that the title contains `Google`. These local titles intentionally do not contain that text. Its assertion should therefore fail and produce its source failure screenshot; do not relabel that failure as a passing live Google check.

The files perform no external network requests. No script has been executed merely by creating these fixtures.
