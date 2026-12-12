"""Check the single Result item from the solved workflow in Lab 04."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['mode'] == ('live' if case == 'live' else 'offline')
    assert item['ticket_id'] == 'T102'
    if case == 'fault':
        assert item['status'] == 'invalid_json' and item['summary'] == ''
        return
    assert item['status'] == 'accepted' and item['priority'] in ('normal', 'urgent')
    assert isinstance(item['summary'], str) and item['summary'].strip()
    if case == 'offline':
        assert item['summary'] == 'VPN connection fails.' and item['priority'] == 'normal'
