# Created by echerniavskaia at 2026/1/21
Feature: Users Page tests
# Requires authenticated user session
# Scenario is not executed due to OAuth-based authentication constraints


  @requires_auth
  Scenario: Users page can be opened from side bar menu
    Given Open home page
    When Click on users button on side bar menu
    Then Verify Users page opens

