from playwright.sync_api import Page
from pathlib import Path

class Payment:
    def __init__(self, page:Page):
        self.page = page

    def fill_payment_details(self, data_id:str, pay_details:str):
        self.page.locator(f'input[data-qa={data_id}]').fill(pay_details)

    def click_on_button_with_name(self, btn_name:str):
        self.page.get_by_role("button", name=btn_name).click()

    def test_download_invoice(self):
        # Wait for the download event BEFORE clicking
        with self.page.expect_download() as download_info:
            self.page.locator("a.check_out").click()  # Download Invoice button

        download = download_info.value

        # Suggested filename from server
        file_name = download.suggested_filename

        # Save file to a custom location
        download_path = Path("downloads") / file_name
        download.save_as(download_path)

        # Verify file exists
        assert download_path.exists()

        # Optional validations
        assert file_name.endswith(".txt") or file_name.endswith(".pdf")