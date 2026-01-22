# IRU Smoke Tests

## Project Overview
This project contains UI automation tests written in Python using Selenium, Behave (BDD), and the Page Object Model pattern.

The goal of the project is to demonstrate:
- UI test structure
- Page Object Model usage
- BDD scenarios with Gherkin
- Reliable element synchronization using explicit waits

## Tech Stack
- Python 3.12
- Selenium
- Chrome browser
- Behave (BDD)
- WebDriver Manager
- Page Object Model (POM)


## Test Scope

### ✅ Covered
- Login page UI validation:
  - Email input field visibility
  - Password input field visibility
  - Continue button clickability

### ⚠️ Documented but Not Executed
- End-to-end UI login flow
- Authenticated application pages (Home, Users)

These scenarios are tagged and excluded from execution due to authentication constraints.
---
## Authentication Note
The application uses OAuth-based authentication with cross-domain redirects.

End-to-end UI login is unstable for automation due to:
- External identity provider redirects
- Dynamic state tokens
- Cross-domain session handling

For this reason, UI automation focuses on validating the Login page UI.
Authenticated scenarios are documented for coverage purposes but are not executed.


## Setup

1. Create virtual environment  
2. Activate it:

```bash
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

Run all smoke tests locally:
```bash
behave
```

Run only smoke tests:
```bash
behave --tags=smoke
```

Run UI test (excluding authenticated scenarios)
```bash
behave --tags ~@requires_auth
```

## Logging
This framework uses Python’s built-in `logging` module for traceability and debugging.
Logs are written to the following file:

```
test_automation.log
```

### What is logged:
- Test run start and finish
- Scenario start and finish
- Page-level actions (navigation, visibility checks)
- Warnings when elements are not found or not visible

Logging is configured once and shared across the framework to avoid duplication
and keep logs consistent across test runs.


## CI Usage
These smoke tests are designed to be executed on every CI run to provide fast feedback
on application availability and critical UI rendering.

Headless browser execution is supported and recommended for CI environments.
Smoke tests validate application availability and critical UI elements,
not full business flows.

## Future Extensions
This smoke test suite is intentionally minimal and focused on application accessibility
and core UI rendering.
As the test suite evolves, additional smoke coverage may include:
- Authentication flow (without MFA automation)
- Application health-check endpoints
- Critical navigation paths
More detailed scenarios would be covered by separate regression or feature-level test suites.


### Design Decisions
This framework intentionally focuses on a minimal, stable smoke-test foundation.
Advanced integrations such as Allure reporting, BrowserStack execution, Headless mode
were intentionally excluded at this stage to keep the framework
simple, readable, and easy to extend as test coverage grows.
