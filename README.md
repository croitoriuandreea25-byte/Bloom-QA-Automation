# Bloom QA Automation

Independent Python / Playwright / pytest QA portfolio for Bloom V6.

## Run locally

```sh
pip install -r requirements.txt
python -m playwright install chromium
pytest --base-url YOUR_V6_PREVIEW_URL --html=reports/index.html --self-contained-html
```

## Architecture

- `pages/bloom.py`: page object
- `tests/test_bloom.py`: 33 parametrized test cases
- `TEST-STRATEGY.md`: scope and limitations
- GitHub Actions: HTML, JUnit and screenshot artifacts

Set repository variable `BLOOM_BASE_URL` to the public V6 preview URL. The default Worker URL may serve an older version. Results are not claimed until CI completes. No private source, credentials or customer data are included.
