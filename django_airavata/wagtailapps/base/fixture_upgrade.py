"""Brings CMS fixtures exported from Wagtail 2 up to the models of the installed Wagtail."""
import json
import tempfile

from django.core.management import call_command
from wagtail.embeds.embeds import get_embed_hash
from wagtail.models import Locale

PAGE_CONTENT_TYPE = ['wagtailcore', 'page']


def load_fixture(path):
    with open(path) as f:
        records = upgrade_records(json.load(f))
    with tempfile.NamedTemporaryFile('w', suffix='.json') as upgraded:
        json.dump(records, upgraded)
        upgraded.flush()
        call_command('loaddata', upgraded.name, verbosity=0)


def upgrade_records(records):
    pages = {r['pk']: r['fields'] for r in records if r['model'] == 'wagtailcore.page'}
    for record in records:
        fields = record['fields']
        if record['model'] == 'wagtailcore.page':
            fields.setdefault('locale', Locale.get_default().pk)
        elif record['model'] == 'wagtailcore.site':
            fields['site_name'] = fields['site_name'] or ''
        elif record['model'] == 'wagtailembeds.embed':
            fields.setdefault('hash', get_embed_hash(fields['url'], fields['max_width']))
        elif record['model'] == 'wagtailcore.grouppagepermission' and 'permission_type' in fields:
            action = {'edit': 'change'}.get(fields['permission_type'], fields['permission_type'])
            del fields['permission_type']
            fields['permission'] = [f'{action}_page', *PAGE_CONTENT_TYPE]
        elif record['model'] == 'wagtailcore.pagelogentry' and 'data_json' in fields:
            fields['data'] = json.loads(fields.pop('data_json')) or {}
        elif record['model'] == 'wagtailcore.pagerevision':
            record['model'] = 'wagtailcore.revision'
            page_id = fields.pop('page')
            page = pages[page_id]
            del fields['submitted_for_moderation']
            fields.update(
                content=json.loads(fields.pop('content_json')),
                content_type=page['content_type'],
                base_content_type=PAGE_CONTENT_TYPE,
                object_id=str(page_id),
                object_str=page['title'])
            page['latest_revision'] = max(page.get('latest_revision') or 0, record['pk'])
    return records
