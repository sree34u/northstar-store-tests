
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

## Configuration Management

Northstar supports environment-based application and test configuration.

### Setup

Create a local environment file:

```bash
cp .env.example .env
```

Update the values in `.env` with your application URL and test credentials.

### Configuration variables

| Variable | Description | Default |
|---|---|---|
| BASE_URL | Application URL | Required |
| SAUCE_USERNAME | Test account username | Required |
| SAUCE_PASSWORD | Test account password | Required |
| HEADLESS | Browser execution mode | true |
| ACTION_TIMEOUT | Default action timeout (ms) | 10000 |
| NAVIGATION_TIMEOUT | Navigation timeout (ms) | 30000 |
| ASSERTION_TIMEOUT | Assertion timeout (ms) | 6000 |

### Browser execution

Headless execution:

```env
HEADLESS=true
```

Headed execution:

```env
HEADLESS=false
```

### Security

- `.env` contains local credentials and must never be committed.
- `.env.example` documents the required configuration without real secrets.
- Required configuration is validated before tests execute.
- Invalid timeout and boolean values result in configuration errors.

## Continuous Integration

Northstar uses GitHub Actions to automatically execute the
Playwright UI automation suite.

The workflow runs on:

- Pull requests targeting main.
- Pushes to main.

The CI pipeline provisions Python, installs project dependencies,
installs Playwright Chromium and executes the complete UI test suite.

Sensitive credentials are managed through GitHub Actions Secrets.

Failed tests cause the workflow to fail.

## Test Framework

- Python
- Playwright
- Pytest
- Pytest Playwright
- Page Object Model
