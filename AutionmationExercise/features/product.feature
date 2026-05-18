Feature: Product Page

  @TestCase_21
  Scenario: Add review on product
    #Home Page
    Given Browser launch
    When Navigated to home page
    Then Verify "Home" is visible in "home_page"
    When Click on "Products" link from "home_page"
    #Product Page
    Then Verify "All Products" is visible in "product_page"
    Given Click view product for any product from product page
    #Product Details Page
    Then Verify "Write Your Review" is visible in "product_details_page"
    Given Enter name "Fazil" email "fazil@gmail.com" and review "Good Product"
    When Click on "Submit" button in "product_details_page"
    Then Verify "Thank you for your review." is visible in "product_details_page"

  @TestCase_22
  Scenario: Add to cart from recommended items
    #Home Page
    Given Browser launch
    When Navigated to home page
    Then Verify "Home" is visible in "home_page"
    When User scrolls to recommended item
    Then Verify "recommended items" is visible in "home_page"
    When Random product add to cart from recommended
    Then Click on "View Cart" link from "home_page"
    #Cart Page
    Then Verify 1 products added to cart

  @TestCase_23
  Scenario: Verify address details in checkout page
    #Home Page
    Given Browser launch
    When Navigated to home page
    Then Verify "Home" is visible in "home_page"
    When Click on "Signup / Login" link from "home_page"
    #Login Page
    Then Verify "New User Signup!" is visible in "login_page"
    Given SignUp name "Gime"
    Given SignUp email "gime@gmail.com"
    When Click on "Signup" button in "login_page"
    #SignUp Page
    Then Verify "ENTER ACCOUNT INFORMATION" is visible in "signup_page"
    Given Check on title whose value "Mr"
    Given Fill the following fields
    |first_name| Gime|
    |last_name|Deo|
    |password|Fazil@123|
    |company|Sutherland|
    |address1|Manikonda|
    |address2|Lanco Hills|
    |state|Telangana|
    |city|Hyderabad|
    |zipcode|500032|
    |mobile_number|9876543210|
    Given Checkbox with checkbox id "newsletter"
    Given Checkbox with checkbox id "optin"
    Given Select the following fields
    |days|11|
    |months|December|
    |years|2002|
    |country|India|
    When Click on "Create Account" button in "signup_page"
    #Home Page
    Then Verify "ACCOUNT CREATED!" is visible in "home_page"
    When Click on "Continue" link from "home_page"
    Then Verify "Logged in as Gime" is visible in "home_page"
    Given Add products to cart
    When Click on "Cart" link from "home_page"
    #Cart Page
    Then Verify cart page is opened
    Then Click on Proceed to checkout button
    #Checkout Page
    Then Verify product is present
    Then Verify delivery address
    Then Verify billing address
    When Click on "Delete Account" link from "checkout_page"
    Then Verify "ACCOUNT DELETED!" is visible in "checkout_page"
    When Click on "Continue" link from "checkout_page"

  @TestCase_24
  Scenario: Download invoice after purchase order
    #Home Page
    Given Browser launch
    When Navigated to home page
    Then Verify "Home" is visible in "home_page"
    Given Add products to cart
    When Click on "Cart" link from "home_page"
    #Cart Page
    Then Verify cart page is opened
    Then Click on Proceed to checkout button
    Then Click on "Register / Login" link from "cart_page"
    #Login Page
    Then Verify "New User Signup!" is visible in "login_page"
    Given SignUp name "Lemme"
    Given SignUp email "lemme@gmail.com"
    When Click on "Signup" button in "login_page"
    #SignUp Page
    Then Verify "ENTER ACCOUNT INFORMATION" is visible in "signup_page"
    Given Check on title whose value "Mr"
    Given Select the following fields
    |days|11|
    |months|December|
    |years|2002|
    |country|India|
    Given Checkbox with checkbox id "newsletter"
    Given Checkbox with checkbox id "optin"
    Given Fill the following fields
    |first_name| Lemme|
    |last_name|Doe|
    |password|Fazil@123|
    |company|Sutherland|
    |address1|Manikonda|
    |address2|Lanco Hills|
    |state|Telangana|
    |city|Hyderabad|
    |zipcode|500032|
    |mobile_number|9876543210|
    When Click on "Create Account" button in "signup_page"
    #Home Page
    Then Verify "ACCOUNT CREATED!" is visible in "home_page"
    When Click on "Continue" link from "home_page"
    Then Verify "Logged in as Lemme" is visible in "home_page"
    When Click on "Cart" link from "home_page"
    #Cart Page
    Then Click on Proceed to checkout button
    #Checkout Page
    Then Verify product is present
    Given Enter description in comment text area "Please deliver asap"
    When Click on "Place Order" link from "checkout_page"
    #Payment Page
    Given Enter payment details "Fazil Shaik" using "name-on-card"
    Given Enter payment details "241011121124" using "card-number"
    Given Enter payment details "241" using "cvc"
    Given Enter payment details "11" using "expiry-month"
    Given Enter payment details "2028" using "expiry-year"
    When Click on "Pay and Confirm Order" button in "payment_page"
    #Home Page
    Then Verify "Congratulations! Your order has been confirmed!" is visible in "home_page"
    Then Test download invoice
    When Click on "Continue" link from "home_page"
    When Click on "Delete Account" link from "home_page"
    Then Verify "ACCOUNT DELETED!" is visible in "home_page"
    When Click on "Continue" link from "home_page"

  @TestCase_25
  Scenario: Verify Scroll Up using Arrow button and Scroll Down functionality
    #Home Page
    Given Browser launch
    When Navigated to home page
    Then Verify "Home" is visible in "home_page"
    When User scrolls to footer
    Then Verify "Subscription" is visible in "home_page"
    When Click on arrow at bottom right side to move upward
    Then Verify "Full-Fledged practice website for Automation Engineers" is visible in "home_page"