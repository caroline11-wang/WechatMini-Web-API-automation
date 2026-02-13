@api
Feature: Login URL status
  Scenario: Login URL returns 200
    Given I have a login URL
    When I request the login URL
    Then the response status should be 200
