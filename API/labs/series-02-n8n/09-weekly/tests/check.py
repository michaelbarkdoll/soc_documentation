"""Check the final Result item from the Lab 09 solution."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['source'] == ('SIU' if case == 'live' else 'offline')
    bad = case == 'fault'
    assert item['week'] == '2026-12-07'
    assert item['csvRows'] == item['unique'] == 4
    assert item['proposed'] == {'printing': 3 if bad else 2, 'network': 1, 'other': 1}
    assert sum(item['proposed'].values()) == item['proposedTotal'] == (5 if bad else 4)
    assert item['differences'] == (['printing'] if bad else [])
    assert item['status'] == ('hold' if bad else 'review')
    assert isinstance(item['summary'], str) and item['summary'].strip()
