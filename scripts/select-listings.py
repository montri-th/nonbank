#!/usr/bin/env python3
"""CityMETER · Non-bank — which records of the research master are the listings of the page: one per place, never the same
branch from two lists.

    python3 -I scripts/select-listings.py --export <folder of the master's tabs as CSV> --out <workbook outside the repository>

The master (CityMETER Non-bank Thailand — Location Research Master, registry research.TH.non-bank) holds the same branch more
than once: as the company registered it (02_VENUES, the branch register of the Department of Business Development and the
pico-finance register of the Fiscal Policy Office, through CityMETER production) and as its brand lists it on its own site
(28_PUBLISHER_BRANCHES, 48_ROUND3_PUBLISHER_BRANCHES). This script chooses, for every brand of the page:

  its own list      where the brand publishes one and the terms the research read neither prohibit nor restrict reuse
                    (54_ROUND4_PUBLICATION_RIGHTS): the branches customers go to, with the points the brand publishes. Its
                    registered records are then left out: they are the same branches.
  the registers     for every other brand. The point is worked out from the registered address, so it is `unverified`: a
                    hollow pin, no building, never a shopfront.
  not on the page   a list whose terms restrict reuse and whose branches no register holds (HELD below prints them).

A brand is the `web_brand_id` of 80_WEB_BRANDS: companies of one brand stand together only where the research found evidence.
Nothing is matched by likeness or by distance. Telephone numbers and addresses are never copied; a registered branch has no
name of its own in the register, so it is called by its subdistrict and district.
"""
import argparse, csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

RESTRICTED = re.compile(r'prohibit|restrict')          # a word of 54_ROUND4_PUBLICATION_RIGHTS `proposed_rights_status` …
IP_ONLY = {'publisher_terms_no_locator_grant_ip_restrictions'}   # … except where only marks and texts are reserved, not the list
ROLES = {                                              # the lists' own role words → the page's format
    'publisher_listed_branch': 'branch', 'customer_service_branch': 'branch', 'publisher_listed_finance_agency': 'agency',
    'head_office_reference': 'head_office', 'head_office_service_unverified': 'head_office', 'aeon_lounge': 'lounge',
    'operations_hub_customer_access_unverified': 'operations_hub', 'publisher_listed_partner_dealer': 'partner_dealer',
    'gold_sale_with_redemption_service_branch': 'gold_redemption_shop', 'appliance_retail_store_finance_channel_unverified': 'appliance_store',
    'direct_sales_service_point': 'direct_sales_point',
}
COLUMNS = ['listing_id', 'brand_id', 'brand_name', 'listing_name', 'format', 'web_group', 'country', 'province', 'district', 'subdistrict_code',
           'operating_status', 'source_kind', 'source_url', 'checked_on', 'source_date', 'latitude', 'longitude', 'geometry_status', 'geometry_role',
           'coordinate_source_url', 'venue_link_id', 'venue_link_status']


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--export', required=True); ap.add_argument('--out', required=True); a = ap.parse_args()
    folder = Path(a.export)
    read = lambda name: list(csv.DictReader(open(folder / f'{name}.csv', encoding='utf-8-sig')))
    brands = {b['brand_key']: b for b in read('80_WEB_BRANDS')}
    lead = {b['web_brand_id']: b for b in sorted(brands.values(), key=lambda b: b['brand_key'] == b['web_brand_id'])}   # the family's own row speaks for it
    links = {(l['listing_tab'], l['listing_id']): l for l in read('81_WEB_HOST_LINKS')}
    rights = {r['brand_key']: r['proposed_rights_status'] for r in read('54_ROUND4_PUBLICATION_RIGHTS') if r['brand_key']}
    web = lambda key: brands[key]['web_brand_id']
    closed = {web(k) for k, v in rights.items() if RESTRICTED.search(v) and v not in IP_ONLY}
    lists = [('28_PUBLISHER_BRANCHES', r, r['brand_id']) for r in read('28_PUBLISHER_BRANCHES')] + [('48_ROUND3_PUBLISHER_BRANCHES', r, r['brand_key']) for r in read('48_ROUND3_PUBLISHER_BRANCHES')]
    own = {web(k) for _, _, k in lists} - closed
    out, held, dropped = [], Counter(), Counter()
    names_of = {}                                          # the province's Thai name by the code the research gives beside it
    for _, r, _ in lists:
        if r['province'] and r['province_area_id'] and r['province'] != 'โคราช': names_of.setdefault(r['province_area_id'], r['province'])
    code6 = lambda v: (re.search(r'/S/(\d{6})$', v or '') or ['', ''])[1]

    def add(tab, rid, new_id, key, row):
        b, l = lead[web(key)], links.get((tab, rid))
        out.append({'listing_id': new_id, 'brand_id': b['web_brand_id'], 'brand_name': b['display_th'], 'web_group': b['web_group'], 'country': 'Thailand',
                    'venue_link_id': l['citymeter_venue_id'] if l else '', 'venue_link_status': l['status'] if l else '', **row})

    for tab, r, key in lists:
        if web(key) in closed:
            held[lead[web(key)]['display_th']] += 1; continue
        rid = r['publisher_record_id']; role = r['venue_role']
        if role not in ROLES: sys.exit(f'STOP: a role this script does not know: {role}')
        # a point is the branch's own where the research found it unique and inside the subdistrict the brand names; else it is not yet checked
        good = (r.get('analytical_point_candidate') or r.get('analytical_unique_point_candidate') or '').upper() == 'TRUE'
        hold = any(w in (r.get('point_review_reasons') or '') for w in ('quality_gate_hold', 'outside_bounds', 'point_missing'))
        lat, lon = (r['latitude'], r['longitude']) if good or not hold else ('', '')
        add(tab, rid, re.sub(r'^NB-PUB-(R3-)?', '', rid), key, {
            'listing_name': re.sub(r'\s+', ' ', r['branch_name']).strip(), 'format': ROLES[role], 'province': names_of.get(r['province_area_id'] or r['geometry_province_area_id'], r['province']), 'district': r['district'],
            'subdistrict_code': code6(r['subdistrict_area_id']), 'operating_status': 'listed_on_brand_locator_not_field_verified', 'source_kind': 'brand_official_locator',
            'source_url': r['source_url'], 'checked_on': r['source_observed_on'], 'source_date': '', 'latitude': lat, 'longitude': lon,
            'geometry_status': 'brand_published_point' if good else 'brand_published_point_to_check' if lat else 'no_usable_point', 'geometry_role': 'official_locator_point' if lat else 'none', 'coordinate_source_url': r['point_source_url'] if lat else ''})
    names = {'DBD_BRANCH': 'company_registry_branch', 'PICO_1359': 'fpo_pico_finance_registry', 'BOT_HQ': 'bot_licence_registry_head_office'}
    for r in read('02_VENUES'):
        key = r['brand_id']
        if web(key) in own:
            dropped[lead[web(key)]['display_th']] += 1; continue
        bkk = r['province'] == 'กรุงเทพมหานคร'
        place = ' '.join(x for x in ((('แขวง' if bkk else 'ต.') + r['subdistrict']) if r['subdistrict'] else '', (('เขต' if bkk else 'อ.') + r['district']) if r['district'] else '') if x)
        head = r['venue_type'] == 'registered_or_head_office'
        add('02_VENUES', r['venue_id'], 'r-' + r['source_record_id'].replace('-', '')[:10], key, {
            'listing_name': f'สำนักงานใหญ่ {place}' if head else f'สาขา {place}', 'format': 'registry_reference' if r['source_count_eligible'] != 'TRUE' else 'head_office' if head else 'branch',
            'province': r['province'], 'district': r['district'], 'subdistrict_code': code6(next(v for k, v in r.items() if k.endswith('_subdistrict_id'))), 'operating_status': 'registered_not_field_verified', 'source_kind': names[r['record_origin']],
            'source_url': 'https://landometer.com/v3/citymeter?d=nonBank', 'checked_on': r['checked_on'][:10], 'source_date': r['source_date'], 'latitude': r['latitude'], 'longitude': r['longitude'],
            'geometry_status': 'estimated_from_registered_address' if r['latitude'] else 'no_usable_point', 'geometry_role': 'address_estimate' if r['latitude'] else 'none', 'coordinate_source_url': ''})
    ids = Counter(x['listing_id'] for x in out)
    if max(ids.values()) > 1: sys.exit(f'STOP: an id twice: {ids.most_common(3)}')
    wb = openpyxl.Workbook(write_only=True)
    ws = wb.create_sheet('LISTINGS'); ws.append(COLUMNS)
    for x in out: ws.append([x[c] for c in COLUMNS])
    used = {x['brand_id'] for x in out}
    cols = ['brand_id', 'name', 'name_en', 'group', 'logo_sha256', 'logo_ext', 'logo_status', 'logo_background', 'logo_source_url', 'checked_on']
    wt = wb.create_sheet('BRANDS'); wt.append(cols)
    for k in sorted(used):
        b = lead[k]; wt.append([k, b['display_th'], b['display_en'], b['web_group'], b['logo_sha256'], b['logo_ext'], b['logo_status'], b['logo_background'], b['logo_source_url'], b['checked_on']])
    wb.save(a.out)
    print(json.dumps({'listings': len(out), 'brands': len(used), 'byGroup': Counter(x['web_group'] for x in out), 'bySource': Counter(x['source_kind'] for x in out), 'byFormat': Counter(x['format'] for x in out),
                      'points': Counter(x['geometry_status'] for x in out), 'linkedToAVenue': sum(bool(x['venue_link_id']) for x in out), 'registeredRecordsReplacedByTheBrandsOwnList': dropped, 'heldBecauseOfTerms': held}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
