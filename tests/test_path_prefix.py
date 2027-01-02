from django.template.loader import get_template
from django.test import SimpleTestCase
from django.urls import set_script_prefix

from django_airavata.url_utils import portal_url


class PathPrefixTests(SimpleTestCase):

    def tearDown(self):
        set_script_prefix('/')

    def test_portal_at_the_root(self):
        self.assertEqual(portal_url('/groups/'), '/groups/')
        self.assertEqual(portal_url('/'), '/')

    def test_portal_under_a_prefix(self):
        set_script_prefix('/portal/')
        self.assertEqual(portal_url('/groups/'), '/portal/groups/')
        self.assertEqual(portal_url('/portal/groups/'), '/portal/groups/')
        self.assertEqual(portal_url('https://example.org/'), 'https://example.org/')
        self.assertEqual(portal_url('//example.org/'), '//example.org/')

    def test_templates_load(self):
        for name in ('base.html', 'tags/breadcrumbs.html', 'blocks/bootstrap/nav-item.html',
                     'django_airavata_wagtail_base/cybergateway_home_page.html',
                     'django_airavata_wagtail_base/includes/gateway_icon.html',
                     'django_airavata_wagtail_base/includes/custom_header_links.html',
                     'django_airavata_wagtail_base/includes/main_menu_navs.html'):
            get_template(name)
