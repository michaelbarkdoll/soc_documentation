"""Check the single Result item from the solved workflow in Lab 03."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['mode'] == ('live' if case == 'live' else 'offline')
    assert item['rows'] == 4
    if case == 'fault':
        assert item['status'] == 'incomplete' and item['missing_requests'] == ['T103']
        assert item['summary'] == ''
        return
    assert item['status'] == 'summarized' and item['printing'] == 2
    assert item['first_request'] == 'Printer pauses midway'
    assert isinstance(item['summary'], str) and item['summary'].strip()
    if case == 'offline':
        assert item['summary'] == 'Two Cedar printing requests, one Oak VPN issue and one unclear Maple request need review.'
