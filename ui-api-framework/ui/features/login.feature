@smoke
Feature: Login and place order
  Scenario: Happy path checkout
    Given I authenticate as a valid buyer
    When I place a standard order
    Then I should see the confirmation receipt
