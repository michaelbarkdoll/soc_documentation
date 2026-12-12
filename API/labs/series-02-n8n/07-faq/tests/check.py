"""Check the final Result item from the Lab 07 solution."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['source'] == ('SIU' if case == 'live' else 'offline')
    assert len(item['shortlist']) == len(set(item['shortlist'])) == 2
    assert set(item['shortlist']) <= {'F1', 'F2', 'F3'}
    if case == 'fault':
        assert item['index'] == 9 and item['status'] == 'hold'
        assert item['citation'] is None and item['passage'] is None
        return
    assert item['status'] == 'inspect'
    assert type(item['index']) is int and item['index'] in (0, 1)
    assert item['citation'] == item['shortlist'][item['index']] == 'F2'
    assert item['passage'] == 'To reach the gateway from home, connect to the SIU VPN first.'
    if case == 'offline':
        assert item['shortlist'] == ['F1', 'F2'] and item['index'] == 1
