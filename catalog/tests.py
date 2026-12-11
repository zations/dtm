from django.test import TestCase
from django.urls import reverse

from .models import Product


class StorefrontTests(TestCase):
    def test_homepage_renders_existing_storefront(self):
        response = self.client.get(reverse("catalog:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Top Deals")
        self.assertContains(response, "/static/Screenshot_4.png")

    def test_search_only_returns_active_matching_products(self):
        Product.objects.create(name="Blue headphones", category="Electronics")
        Product.objects.create(name="Red jacket", category="Fashion")
        Product.objects.create(
            name="Hidden headphones",
            category="Electronics",
            is_active=False,
        )

        response = self.client.get(reverse("catalog:home"), {"q": "headphones"})

        self.assertContains(response, "Blue headphones")
        self.assertNotContains(response, "Red jacket")
        self.assertNotContains(response, "Hidden headphones")
