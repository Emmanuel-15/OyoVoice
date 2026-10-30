from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse

from .models import Achievement


class OyoVoicePageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.achievement = Achievement.objects.create(
            title="Community health centre",
            summary="A new health centre serving local residents.",
            description="The centre provides essential services.",
            category="healthcare",
            status="completed",
        )

    def test_existing_pages_render_and_load_static_assets(self):
        routes = (
            reverse("home"),
            reverse("achievement"),
            reverse("sector", args=["healthcare"]),
            reverse("achievement_details", args=[self.achievement.pk]),
        )

        for route in routes:
            with self.subTest(route=route):
                response = self.client.get(route)
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "OyoVoice")
                self.assertContains(response, "OyoEcho/css/oyovoice.css")
                self.assertContains(response, "OyoEcho/js/oyovoice.js")
                self.assertContains(response, "OyoEcho/images/oyo-state-crest.png")

        self.assertTrue(finders.find("OyoEcho/css/oyovoice.css"))
        self.assertTrue(finders.find("OyoEcho/js/oyovoice.js"))
        self.assertTrue(finders.find("OyoEcho/images/oyo-state-crest.png"))

    def test_achievement_links_connect_list_sector_and_detail_pages(self):
        detail_url = reverse("achievement_details", args=[self.achievement.pk])
        list_response = self.client.get(reverse("achievement"))
        sector_response = self.client.get(reverse("sector", args=["healthcare"]))
        detail_response = self.client.get(detail_url)

        self.assertContains(list_response, f'href="{detail_url}"')
        self.assertContains(sector_response, f'href="{detail_url}"')
        self.assertContains(detail_response, reverse("sector", args=["healthcare"]))
        self.assertContains(detail_response, reverse("achievement"))

    def test_home_filters_achievements_by_search_sector_and_status(self):
        response = self.client.get(
            reverse("home"),
            {"search": "health", "category": "healthcare", "status": "completed"},
        )

        self.assertContains(response, "Community health centre")
        self.assertEqual(response.context["achievements"].count(), 1)

    def test_each_sector_route_is_available(self):
        for category, _label in Achievement.CATEGORY_CHOICES:
            with self.subTest(category=category):
                response = self.client.get(reverse("sector", args=[category]))
                self.assertEqual(response.status_code, 200)
