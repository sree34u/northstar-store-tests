
# Northstar Store - Playwright Automation

UI automation framework built using Python, Playwright and Pytest.

## Test Architecture

The project uses Page Object Model (POM) to separate page interactions from test logic.

## Test Execution Profiles

Tests are categorized using custom Pytest markers.

| Marker | Description |
|---|---|
| smoke | Critical application functionality |
| regression | Broader functional regression coverage |
| e2e | End-to-end user journeys |

### Run all tests

```bash
pytest
```

### Run smoke tests

```bash
pytest -m smoke
```

### Run regression tests

```bash
pytest -m regression
```

### Run end-to-end tests

```bash
pytest -m e2e
```

### Combine markers

Run tests belonging to both smoke and e2e:

```bash
pytest -m "smoke and e2e"
```

Run tests belonging to either smoke or regression:

```bash
pytest -m "smoke or regression"
```

Exclude smoke tests:

```bash
pytest -m "not smoke"
```

## Test Discovery and Verification

List registered markers:

```bash
pytest --markers
```

Preview tests selected by a marker:

```bash
pytest --collect-only -m smoke
pytest --collect-only -m regression
pytest --collect-only -m e2e
```

## Test Framework

- Python
- Playwright
- Pytest
- Pytest Playwright
- Page Object Model
