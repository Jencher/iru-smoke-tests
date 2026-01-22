# Created by echerniavskaia at 2026/1/21
Feature: Tests for Home Page UI
# Requires authenticated user session
# Scenario is not executed due to OAuth-based authentication constraints


@requires_auth
  Scenario: UI elements are presented on the page
    Given Open home page
    Then Verify sidebar is presented
    Then Verify logo is visible
    Then Verify users page button is clickable