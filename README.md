# Northstar Store — Test Automation Framework

[![UI Tests CI](https://github.com/sree34u/northstar-store-tests/actions/workflows/ui-tests.yml/badge.svg?branch=main)](https://github.com/sree34u/northstar-store-tests/actions/workflows/ui-tests.yml)

A Python-based test automation project demonstrating UI and REST API automation using Playwright and Pytest.

The project combines a Page Object Model (POM) architecture for UI testing with a reusable API automation framework, backed by an independent FastAPI application and PostgreSQL database.

## Project Overview

Northstar contains two independently executable automation suites:

| Component | Technology | Purpose |
|---|---|---|
| UI Automation | Python, Playwright, Pytest | Browser-based functional testing |
| API Automation | Playwright APIRequestContext, Pytest | REST API testing |
| Test API | FastAPI, Pydantic | Self-controlled API testing target |
| Database | PostgreSQL, SQLAlchemy | Persistent test application data |
| Database Migrations | Alembic | Repeatable database schema management |
| CI | GitHub Actions | Automated UI test execution |

## Test Architecture

### UI Automation

The UI automation framework uses the Page Object Model (POM) to separate page interactions and application-specific logic from test cases.

Key components:
- Page Objects for reusable page interactions.
- Pytest fixtures for browser, page and test configuration.
- Environment-based configuration.
- Pytest markers for test categorization.
- GitHub Actions workflow for automated UI test execution.

The existing SauceDemo application is the UI automation target.

### API Automation

The API automation framework uses a separate FastAPI application as its testing target.

Key components:
- Reusable Playwright `APIRequestContext`.
- Shared API client for HTTP operations.
- Pytest fixtures for request-context lifecycle.
- Automated test-data creation and cleanup.
- Positive and negative API test coverage.
- PostgreSQL persistence through SQLAlchemy.
- Alembic database migrations.

The API backend is independent of the SauceDemo UI application.

## API Backend

### Technology Stack

- FastAPI
- Python
- Pydantic
- PostgreSQL
- SQLAlchemy
- Alembic

### Available Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/products/` | Create a product |
| GET | `/products/` | List products |
| GET | `/products/{product_id}` | Retrieve a product |
| PATCH | `/products/{product_id}` | Update a product |
| DELETE | `/products/{product_id}` | Delete a product |

Interactive API documentation is available at `/docs` when the backend is running.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sree34u/northstar-store-tests.git
cd northstar-store-tests
```

### 2. Set up the Python environment

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
pip install -r backend/requirements.txt
```

Install Playwright browsers if they are not already installed:

```bash
playwright install chromium
```

### 3. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Configure the required UI and API settings in `.env`.

Do not commit `.env` or real credentials.

### 4. Configure PostgreSQL

Install and start PostgreSQL.

Create a database and database user for the Northstar API. Configure the database connection string in `.env`.

Example configuration:

```env
DATABASE_URL=postgresql+psycopg://northstar_user:your_password@localhost:5432/northstar_api
API_BASE_URL=http://127.0.0.1:8000
API_TIMEOUT=10000
```

### 5. Initialize the database

Run the Alembic migration from the repository root:

```bash
alembic -c backend/alembic.ini upgrade head
```

### 6. Start the API backend

Start the FastAPI application:

```bash
uvicorn backend.app.main:app --reload
```

The API will be available at:

- Health check: `http://127.0.0.1:8000/health`
- Interactive documentation: `http://127.0.0.1:8000/docs`

Keep the backend running in a separate terminal while executing API tests.

## Test Execution

### API Tests

Run the complete API test suite:

```bash
pytest tests/api/ -m api -v
```

### UI Tests

Run UI tests independently:

```bash
pytest tests/ -m "not api" -v
```

### Complete Test Suite

With the API backend running, execute:

```bash
pytest
```

### Test Coverage

The API test suite covers:

- Health endpoint validation.
- Product creation and retrieval.
- Product listing.
- Partial product updates.
- Product deletion.
- HTTP status-code validation.
- Response headers and payload validation.
- Missing required fields.
- Invalid request payloads.
- Malformed JSON.
- Nonexistent resource handling.
- Test-data cleanup.

## Pytest Test Profiles

The project uses custom Pytest markers to organize test execution.

| Marker | Description |
|---|---|
| `smoke` | Critical application functionality |
| `regression` | Broader functional regression coverage |
| `e2e` | End-to-end user journeys |
| `api` | REST API automation tests |

Run specific test groups:

```bash
pytest -m smoke
pytest -m regression
pytest -m e2e
pytest -m api
```

Combine markers:

```bash
pytest -m "smoke and e2e"
pytest -m "smoke or regression"
pytest -m "not smoke"
```

Preview test collection:

```bash
pytest --collect-only
pytest --collect-only -m api
```

List registered markers:

```bash
pytest --markers
```

## Configuration Management

Northstar uses environment variables to manage application and test configuration.

### UI Configuration

| Variable | Description |
|---|---|
| `BASE_URL` | UI application URL |
| `SAUCE_USERNAME` | SauceDemo test username |
| `SAUCE_PASSWORD` | SauceDemo test password |
| `HEADLESS` | Browser execution mode |
| `ACTION_TIMEOUT` | Default action timeout |
| `NAVIGATION_TIMEOUT` | Navigation timeout |
| `ASSERTION_TIMEOUT` | Assertion timeout |

### API Configuration

| Variable | Description |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string |
| `API_BASE_URL` | FastAPI application URL |
| `API_TIMEOUT` | API request timeout in milliseconds |

### Security Practices

- Local credentials and secrets are stored in `.env`.
- `.env` is excluded from version control.
- `.env.example` documents the required configuration without exposing secrets.
- Application and test configuration is environment-driven.

## Continuous Integration

Northstar uses GitHub Actions to automatically execute the UI automation suite.

The current workflow:
- Runs on pushes to `main`.
- Runs on pull requests targeting `main`.
- Provisions the Python environment.
- Installs project dependencies.
- Installs Playwright Chromium.
- Executes the UI test suite.
- Reports failures through GitHub Actions.

Sensitive credentials are configured using GitHub Actions Secrets.

**Current CI scope:** UI automation. API automation is currently executed independently against the locally running FastAPI backend.

## Repository Structure

```text
northstar-store-tests/
│
├── .github/
│   └── workflows/
│       └── ui-tests.yml
│
├── api/
│   ├── __init__.py
│   ├── config.py
│   └── client.py
│
├── backend/
│   ├── alembic/
│   ├── alembic.ini
│   ├── app/
│   │   ├── routers/
│   │   ├── __init__.py
│   │   ├── crud.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   └── requirements.txt
│
├── config/
├── pages/
├── test_data/
├── tests/
│   └── api/
│       ├── conftest.py
│       ├── test_health.py
│       ├── test_products.py
│       └── test_product_negative.py
│
├── tools/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
└── README.md
```

## Technology Stack

| Area | Technologies |
|---|---|
| Programming Language | Python |
| UI Automation | Playwright |
| API Automation | Playwright APIRequestContext |
| Test Framework | Pytest |
| API Development | FastAPI |
| Data Validation | Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
