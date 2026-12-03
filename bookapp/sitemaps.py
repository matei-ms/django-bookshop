from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Gen

class GenSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Gen.objects.order_by('nume')

class VederiStaticeSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return ['index', 'despre', 'produse', 'contact']

    def location(self, item):
        return reverse(item)