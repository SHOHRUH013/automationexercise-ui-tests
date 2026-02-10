from .base_page import BasePage


class ProductsPage(BasePage):
    BASE = "https://www.automationexercise.com"
    CONTINUE_SHOPPING = "button.btn.btn-success.close-modal"
    VIEW_CART = "a[href='/view_cart']"

    def add_product_by_id_from_details(self, product_id: int):
        # Directly open product details (avoids flaky product listing overlays)
        self.page.goto(f"{self.BASE}/product_details/{product_id}", wait_until="domcontentloaded")

        # On details page usually only 1 add-to-cart button exists
        # Try robust options in order:
        try:
            self.page.get_by_role("button", name="Add to cart").click(timeout=15000)
        except Exception:
            try:
                self.page.locator("button.cart").click(timeout=15000)
            except Exception:
                # Last resort: any visible "Add to cart"
                self.page.get_by_text("Add to cart", exact=False).first.click(timeout=15000)

        # Modal appears → Continue shopping (for first product)
        # Sometimes modal is slow; safe wait
        if self.page.locator(self.CONTINUE_SHOPPING).is_visible():
            self.page.locator(self.CONTINUE_SHOPPING).click()
        else:
            # Try short wait, then click if shows up
            try:
                self.page.wait_for_selector(self.CONTINUE_SHOPPING, timeout=5000)
                self.page.locator(self.CONTINUE_SHOPPING).click()
            except Exception:
                pass

    def add_two_products_fast(self):
        # pick 2 stable product IDs
        self.add_product_by_id_from_details(1)
        self.add_product_by_id_from_details(2)

        # After second add, open cart (either from modal or navbar link)
        try:
            self.page.wait_for_selector(self.VIEW_CART, timeout=8000)
            self.page.locator(self.VIEW_CART).click()
        except Exception:
            # fallback: direct cart
            self.page.goto(f"{self.BASE}/view_cart", wait_until="domcontentloaded")
