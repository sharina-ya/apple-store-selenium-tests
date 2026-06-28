Feature: Apple Store Automation

  Scenario: Search for iPhone
    Given I am on the homepage
    When I search for "iPhone"
    Then I should see results