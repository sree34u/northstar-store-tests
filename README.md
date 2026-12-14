# Northstar Store — UI & API Test Automation Framework

[![UI Tests CI](https://github.com/sree34u/northstar-store-tests/actions/workflows/ui-tests.yml/badge.svg?branch=main)](https://github.com/sree34u/northstar-store-tests/actions/workflows/ui-tests.yml)

A Python-based test automation project built with **Playwright and Pytest**, covering browser-based functional testing and REST API automation.

Northstar demonstrates how I approach test automation: designing reusable test components, separating test logic from application interactions, validating positive and negative scenarios, managing test data, and integrating automated tests into CI.

The project consists of two independently executable test suites:

- **UI automation:** Tests the SauceDemo e-commerce application using Playwright and the Page Object Model.
- **API automation:** Tests a separately developed FastAPI application using Playwright's `APIRequestContext`, with PostgreSQL-backed persistence.

---

## What This Project Demonstrates

| Capability | Implementation |
|---|---|
| Browser automation | Playwright |
| Test framework | Pytest |
| Framework architecture | Page Object Model (POM) |
| API testing | Playwright APIRequestContext |
| Reusable API client | Shared API client abstraction |
| Test setup and teardown | Pytest fixtures |
| Test isolation | Function-scoped browser and API resources |
| Configuration | Environment variables and Python settings |
| Backend application | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database migrations | Alembic |
| Parallel execution | pytest-xdist |
| Continuous integration | GitHub Actions |

## 1. UI Test Automation

The UI automation suite uses [SauceDemo](https://www.saucedemo.com/) as its application under test.

It follows the **Page Object Model (POM)** to keep browser interactions and page-specific behaviour separate from test cases.

### Implemented Test Areas

| Area | Test Coverage |
|---|---|
| Authentication | Login functionality |
| Product catalogue | Product listing and catalogue validation |
| Product details | Product information and product interactions |
| Shopping cart | Adding, removing and validating cart items |
| Checkout | Checkout flow and form validation |
| Shopping journey | End-to-end shopping scenarios |
| Test isolation | Validation of independent test execution |

### Framework Design

- Page Objects encapsulate page-specific locators and interactions.
- Pytest fixtures manage page objects and common test prerequisites.
- Session-scoped settings provide shared configuration.
- Function-scoped Playwright pages provide test isolation.
- Configurable browser behaviour and timeout settings support different execution environments.
- Pytest markers support test categorisation.

**Explore the implementation:** [`pages/`](pages/) · [`tests/ui/`](tests/ui/) · [`conftest.py`](conftest.py)

## 2. API Test Automation

The API suite tests an independently developed FastAPI application.

Instead of relying on an external API, I built a small backend specifically to provide a controllable testing environment with persistent data and predictable application behaviour.

The test framework uses Playwright's `APIRequestContext` and a reusable API client.

### API Functionality

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/products/` | Create a product |
| GET | `/products/` | Retrieve the product collection |
| GET | `/products/{product_id}` | Retrieve an individual product |
| PATCH | `/products/{product_id}` | Partially update a product |
| DELETE | `/products/{product_id}` | Delete a product |

### API Test Coverage

The current suite includes:

- Health endpoint validation.
- Product creation and response validation.
- Product retrieval and listing.
- Partial product updates.
- Product deletion and subsequent retrieval validation.
- Invalid and missing request data.
- Negative scenarios involving malformed requests and nonexistent resources.
- HTTP status-code and response validation.
- Test-data creation and cleanup through API fixtures.

### API Test Design

- A shared API client provides reusable HTTP methods.
- Pytest fixtures manage the API request-context lifecycle.
- A product factory creates test data dynamically.
- Created resources are tracked and cleaned up after test execution.
- Tests validate API behaviour through HTTP responses rather than directly manipulating database records.

**Explore the implementation:** [`api/`](api/) · [`tests/api/`](tests/api/) · [`backend/`](backend/)

## 3. Independent FastAPI Backend

The API backend is a separate application developed to support API automation.

It uses:

- **FastAPI** for REST API development.
- **Pydantic** for request and response validation.
- **SQLAlchemy** for database interaction.
- **PostgreSQL** for persistent storage.
- **Alembic** for database schema migrations.

Interactive API documentation is available through FastAPI's Swagger UI at `/docs` when the backend is running.

The backend is independent of SauceDemo. The UI and API suites therefore exercise different applications.

## 4. Continuous Integration

The project uses GitHub Actions to execute the UI automation suite.

[![UI Tests CI](https://github.com/sree34u/northstar-store-tests/actions/workflows/ui-tests.yml/badge.svg?branch=main)](https://github.com/sree34u/northstar-store-tests/actions/workflows/ui-tests.yml)

The current workflow:

1. Triggers on pushes and pull requests targeting `main`.
2. Checks out the repository.
3. Sets up Python 3.12.
4. Installs project dependencies.
5. Installs Playwright Chromium and its system dependencies.
6. Executes UI tests using four parallel workers.

**Current CI scope:** The GitHub Actions workflow runs UI tests. API tests are currently executed locally against the separately running FastAPI backend.

Workflow configuration: [`.github/workflows/ui-tests.yml`](.github/workflows/ui-tests.yml)

## 5. Running the Tests Locally

### Prerequisites

- Python 3.12
- PostgreSQL
- Git

### Clone the Repository

```bash
git clone https://github.com/sree34u/northstar-store-tests.git
cd northstar-store-tests
```

### Create a Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
pip install -r backend/requirements.txt
```

Install the Chromium browser:

```bash
playwright install chromium
```

### Configure Environment Variables

Create a local environment file:

```bash
cp .env.example .env
```

Configure the SauceDemo credentials and other required settings.

Example configuration:

```env
BASE_URL=https://www.saucedemo.com/

SAUCE_USERNAME=your_username
SAUCE_PASSWORD=your_password

HEADLESS=true

ACTION_TIMEOUT=10000
NAVIGATION_TIMEOUT=30000
ASSERTION_TIMEOUT=6000

DATABASE_URL=postgresql+psycopg://northstar_user:your_password@localhost:5432/northstar_api

API_BASE_URL=http://127.0.0.1:8000
API_TIMEOUT=10000
```

Do not commit `.env` or real credentials.

### Run UI Tests

```bash
pytest tests/ui/
```

Run UI tests in parallel:

```bash
pytest tests/ui/ -n 4
```

Run a specific test module:

```bash
pytest tests/ui/test_login.py
pytest tests/ui/test_cart.py
pytest tests/ui/test_checkout.py
```

### Run API Tests

First, create a PostgreSQL database and configure the `DATABASE_URL` in `.env`.

Apply database migrations:

```bash
alembic -c backend/alembic.ini upgrade head
```

Start the FastAPI backend:

```bash
uvicorn backend.app.main:app --reload
```

In a separate terminal, run:

```bash
pytest tests/api/ -m api
```

### Run All Tests

With PostgreSQL configured and the API backend running:

```bash
pytest
```

## 6. Test Organisation

The project uses custom Pytest markers to categorise tests.

| Marker | Purpose |
|---|---|
| `smoke` | Critical functionality |
| `regression` | Regression test categorisation |
| `e2e` | End-to-end test categorisation |
| `api` | API automation tests |

Examples:

```bash
pytest -m smoke
pytest -m regression
pytest -m e2e
pytest -m api
```

Preview collected tests:

```bash
pytest --collect-only
```

## 7. Repository Structure

```text
northstar-store-tests/
│
├── .github/
│   └── workflows/
│       └── ui-tests.yml
│
├── api/
│   ├── client.py
│   └── config.py
│
├── backend/
│   ├── alembic/
│   ├── alembic.ini
│   ├── app/
│   │   ├── routers/
│   │   ├── crud.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   └── requirements.txt
│
├── config/
│   └── settings.py
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── product_details_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── api/
│   │   ├── conftest.py
│   │   ├── test_health.py
│   │   ├── test_products.py
│   │   └── test_product_negative.py
│   │
│   ├── config/
│   └── ui/
│       ├── test_login.py
│       ├── test_product_catalog.py
│       ├── test_product_details.py
│       ├── test_cart.py
│       ├── test_checkout.py
│       ├── test_shopping_journey.py
│       └── test_fixture_isolation.py
│
├── tools/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
└── README.md
```

## 8. Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| UI Automation | Playwright |
| API Automation | Playwright APIRequestContext |
| Test Framework | Pytest |
| Test Parallelisation | pytest-xdist |
| Backend | FastAPI |
| Data Validation | Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Configuration | python-dotenv, pydantic-settings |
| Version Control | Git and GitHub |
| CI | GitHub Actions |

---

## Project Status

Northstar is an evolving test automation project. Its current focus is on strengthening the UI and API frameworks, expanding meaningful test coverage, improving execution reliability, and developing CI capabilities.

The repository is intended to demonstrate practical SDET skills through implementation rather than a collection of isolated automation examples.