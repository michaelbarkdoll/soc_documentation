"""Check the single Result item from the solved workflow in Lab 05."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['mode'] == ('live' if case == 'live' else 'offline')
    assert item['threshold'] == 0.8
    assert 0 <= item['clarity'] <= 1
    if case == 'fault':
        assert item['ticket_id'] == 'T104' and item['route'] == 'review'
        assert item['topic'] == 'network' and item['clarity'] == 0.18
        return
    assert item['ticket_id'] == 'T102'
    assert item['topic'] in ('printing', 'network', 'other')
    expected = item['topic'] if (item['clarity'] >= 0.8 and item['topic'] != 'other') else 'review'
    assert item['route'] == expected, 'Queue must follow the decision and threshold.'
    if case == 'offline':
        assert item['route'] == 'network' and item['clarity'] == 0.96
