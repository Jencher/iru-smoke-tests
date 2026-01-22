# Created by echerniavskaia at 2026/1/21
Feature: User Login
  ##Includes valid credentials for practice

  @flaky
  Scenario: User can successfully login
    Given Open login page
    When User enters email "test@gmail.com"
    And User enters password "password"
    And User clicks Continue button

