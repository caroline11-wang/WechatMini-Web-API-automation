@ui @smoke
Feature: Lantern HQ login and space selection
  Scenario: Login and enter HQ space
    Given I have the Lantern login URL
    When I login via QR and enter the HQ space
    Then I should land in the HQ space
    And I am on the HQ user query page
    When I query user for dealer "品牌直营" and account "17317356077"
    Then the HQ user query page should be visible
