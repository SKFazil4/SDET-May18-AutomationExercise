from pytest_bdd import given, when, then, parsers, scenarios
from pages.home_page import Home
from pages.product_page import Product
from pages.cart_page import Cart
from pages.signup_page import SignUp
from pages.login_page import Login
from pages.product_details_page import ProductDetail
from pages.checkout_page import Checkout
from pages.payment_page import Payment
from _pytest.fixtures import FixtureRequest

scenarios("../features/product.feature")

# Home Page
@given("Browser launch")
def launch_browser(home_page:Home):
    pass

@when("Navigated to home page")
def navigate_to_home_page(home_page:Home):
    home_page.navigate_to_home()
#[Home, Product]
@then(parsers.parse('Verify "{text_display}" is visible in "{page_name:w}"'))
def find_out_the_given_text_in_home(request:FixtureRequest,text_display:str, page_name:str):
    page_obj = request.getfixturevalue(page_name)
    page_obj.verify_text_visibility(text_display)

@when(parsers.parse('Click on "{link_name}" link from "{page_name:w}"'))
@then(parsers.parse('Click on "{link_name}" link from "{page_name:w}"'))
def when_click_on_link_from_home(request:FixtureRequest, page_name:str, link_name:str):
    page_obj = request.getfixturevalue(page_name)
    page_obj.click_on_link_with_name(link_name)

@when("User scrolls to recommended item")
def user_scrolls_to_recommended_item(home_page:Home):
    home_page.scroll_to_recommended_item()

@when("User scrolls to footer")
def user_scrolls_to_footer(home_page:Home):
    home_page.scroll_to_footer()

@when("Click on arrow at bottom right side to move upward")
def user_scrolls_to_up(home_page:Home):
    home_page.scroll_to_up()

@when("Random product add to cart from recommended")
def add_product_to_cart_from_recommended(home_page:Home):
    home_page.add_to_cart_from_recommended()

@given("Add products to cart")
def add_products_to_cart(home_page:Home):
    home_page.add_random_products()

#Login Page
@given(parsers.parse('SignUp name "{user_name}"'))
def enter_signup_name_value(login_page:Login, user_name:str):
    login_page.enter_signup_name(user_name)

@given(parsers.parse('SignUp email "{user_email}"'))
def enter_signup_email_value(login_page:Login, user_email:str):
    login_page.enter_signup_email(user_email)


# SignUp Page

@given(parsers.parse('Check on title whose value "{title_val}"'))
def check_on_title_name(signup_page:SignUp, title_val:str):
    signup_page.click_radio_btn_by_value(title_val)

@given("Fill the following fields")
def fill_text_data_in_element(signup_page:SignUp, context:dict, datatable:list):
    context["data_dict"] = {row[0]:row[1] for row in datatable}
    for row in datatable:
        element_id = row[0]
        value = row[1]
        signup_page.fill_data_input_text_by_id(element_id, value)

@given("Select the following fields")
def select_option_using_id_and_value(signup_page:SignUp, datatable:list):
    for row in datatable:
        element_id = row[0]
        value = row[1]
        signup_page.select_option_by_id(element_id, value)


@given(parsers.parse('Checkbox with checkbox id "{checkbox_id}"'))
def check_checkbox_by_its_id(signup_page:SignUp, checkbox_id:str):
    signup_page.click_checkbox_by_id(checkbox_id)


#Product Page
@given("Click view product for any product from product page")
def click_view_product_for_any_product(product_page:Product):
    product_page.click_view_product_from_product_page()

#Product Details Page
@given(parsers.parse('Enter name "{name}" email "{email}" and review "{review}"'))
def enter_review_details(product_details_page:ProductDetail, name:str, email:str, review:str):
    product_details_page.enter_review_details(name, email, review)

@when(parsers.parse('Click on "{btn_name}" button in "{page_name:w}"'))
def click_on_button_in_product_page(request:FixtureRequest, page_name:str, btn_name:str):
    page_obj = request.getfixturevalue(page_name)
    page_obj.click_on_button_with_name(btn_name)

#Cart Page
@then(parsers.parse('Verify {products_num:d} products added to cart'))
def check_for_products_count(cart_page:Cart,products_num:int):
    cart_page.verify_no_of_products(products_num)

@then("Verify cart page is opened")
def verify_cart_page_opened(cart_page:Cart):
    cart_page.check_cart_page_open()

@then("Click on Proceed to checkout button")
def click_on_proceed_to_checkout(cart_page:Cart):
    cart_page.click_proceed_to_checkout()

#Checkout Page
@then("Verify product is present")
def verify_product_is_present(checkout_page:Checkout):
    checkout_page.check_products_is_present()

@given(parsers.parse('Enter description in comment text area "{description}"'))
def enter_description_in_comment(checkout_page:Checkout,description:str):
    checkout_page.fill_comment_description(description)

@then("Verify delivery address")
def verify_delivery_address(checkout_page:Checkout,context:dict):
    checkout_page.validate_delivery_address(context["data_dict"])

@then("Verify billing address")
def verify_billing_address(checkout_page:Checkout, context:dict):
    checkout_page.validate_billing_address(context["data_dict"])

#Payment Page
@given(parsers.parse('Enter payment details "{input_data}" using "{data_id}"'))
def enter_payment_details(payment_page:Payment, input_data:str, data_id:str):
    payment_page.fill_payment_details(data_id, input_data)

@then("Test download invoice")
def verify_download_invoice(payment_page:Payment):
    payment_page.test_download_invoice()