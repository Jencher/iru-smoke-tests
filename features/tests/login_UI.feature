# Created by echerniavskaia at 2026/1/21
Feature: Tests for Login Page UI

Scenario: Login page elements are visible
  Given Open login page
  Then Verify email field is visible
  And Verify password field is visible
  And Verify continue button is clickable
