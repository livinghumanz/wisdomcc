from django.test import TestCase
from django.urls import reverse


class PublicPagesTests(TestCase):
    def test_public_pages_render(self):
        for name in ('Home', 'about', 'course', 'speech-therapy', 'gallery'):
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_nav_anchors_exist_on_courses_page(self):
        # The navbar links to /Course-Services/#academics and #vac.
        response = self.client.get(reverse('course'))
        self.assertContains(response, 'id="academics"')
        self.assertContains(response, 'id="vac"')

    def test_speech_therapy_uses_client_seo_title(self):
        response = self.client.get(reverse('speech-therapy'))
        self.assertContains(response, 'Trusted Speech Therapy Centre in Redhills, Chennai for Children')
