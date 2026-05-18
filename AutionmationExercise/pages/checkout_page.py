from playwright.sync_api import Page, expect

class Checkout:
    def __init__(self, page:Page):
        self.page = page

    def click_on_link_with_name(self, link_name: str):
        self.page.get_by_role("link", name=link_name).click()

    def check_products_is_present(self):
        products_count = self.page.locator("#cart_info tbody tr").count()
        assert products_count >= 1

    def verify_text_visibility(self, text:str):
        expect(self.page.get_by_text(text)).to_be_visible()

    def fill_comment_description(self, description:str):
        self.page.locator("#ordermsg textarea").fill(description)

    def validate_total_price_per_product(self):
        products = self.page.locator("#cart_info tbody tr")
        products_count = products.count()-1
        assert products_count >= 1
        total_product_price = 0
        for i in range(products_count):
            product_price = products.nth(i).locator(".cart_price p").text_content()
            product_price = int(product_price.split(" ")[1])
            product_quantity = products.nth(i).locator(".cart_quantity button").text_content()
            product_quantity = int(product_quantity)
            product_total_price = products.nth(i).locator(".cart_total p").text_content()
            product_total_price = int(product_total_price.split(" ")[1])
            assert product_price*product_quantity == product_total_price
            total_product_price += product_total_price
        return total_product_price

    def validate_total_products_amount(self, products_total_price:int):
        total_row = self.page.locator("#cart_info tbody tr").last
        total_amount = total_row.locator("td p").text_content()
        total_amount = int(total_amount.split(" ")[1])
        assert total_amount == products_total_price

    def validate_delivery_address(self, data_dict:dict):
        delivery_address = self.page.locator("#address_delivery")
        full_name = f'{data_dict["first_name"]} {data_dict["last_name"]}'
        da_fullname = delivery_address.locator(".address_firstname.address_lastname").inner_text()
        assert full_name in da_fullname

        company = data_dict["company"]
        da_company = delivery_address.locator(".address_address1.address_address2").nth(0).inner_text()
        assert company == da_company

        address1 = data_dict["address1"]
        da_address1 = delivery_address.locator(".address_address1.address_address2").nth(1).inner_text()
        assert address1 == da_address1

        address2 = data_dict["address2"]
        da_address2 = delivery_address.locator(".address_address1.address_address2").nth(2).inner_text()
        assert address2 == da_address2

        city_state_pincode = f'{data_dict["city"]} {data_dict["state"]} {data_dict["zipcode"]}'
        da_city_state_pincode = delivery_address.locator(".address_city.address_state_name.address_postcode").inner_text()
        assert city_state_pincode == da_city_state_pincode

        mobile_number = data_dict["mobile_number"]
        da_mobile_number = delivery_address.locator(".address_phone").inner_text()
        assert mobile_number == da_mobile_number


    def validate_billing_address(self, data_dict:dict):
        delivery_address = self.page.locator("#address_invoice")
        full_name = f'{data_dict["first_name"]} {data_dict["last_name"]}'
        da_fullname = delivery_address.locator(".address_firstname.address_lastname").inner_text()
        assert full_name in da_fullname

        company = data_dict["company"]
        da_company = delivery_address.locator(".address_address1.address_address2").nth(0).inner_text()
        assert company == da_company

        address1 = data_dict["address1"]
        da_address1 = delivery_address.locator(".address_address1.address_address2").nth(1).inner_text()
        assert address1 == da_address1

        address2 = data_dict["address2"]
        da_address2 = delivery_address.locator(".address_address1.address_address2").nth(2).inner_text()
        assert address2 == da_address2

        city_state_pincode = f'{data_dict["city"]} {data_dict["state"]} {data_dict["zipcode"]}'
        da_city_state_pincode = delivery_address.locator(
            ".address_city.address_state_name.address_postcode").inner_text()
        assert city_state_pincode == da_city_state_pincode

        mobile_number = data_dict["mobile_number"]
        da_mobile_number = delivery_address.locator(".address_phone").inner_text()
        assert mobile_number == da_mobile_number






















