@api
Feature: Order API
  Scenario: Create order successfully
    Given I have a valid order payload
    When I submit the order
    Then the order should be created
