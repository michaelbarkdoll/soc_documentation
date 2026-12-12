"""Check the final Result item from the Lab 10 solution."""


def check(item, case):
    assert case in ('offline', 'fault', 'live', 'replay')
    assert item['source'] == ('SIU' if case == 'live' else 'offline')
    if case == 'fault':
        assert item['status'] == 'blocked' and item['created'] == 0
        assert item['keys'] == item['rows'] == 4 and item['missing'] == ['T104']
        return
    assert item['status'] == 'verified'
    assert item['created'] == (0 if case == 'replay' else 4)
    assert item['drafts'] == item['unique'] == item['csvRows'] == 4
    assert item['outbox'] == ['T101', 'T102', 'T103']
    assert item['rejected'] == ['T104']
    assert len(item['outbox']) + len(item['rejected']) == item['drafts']
    assert set(item['outbox']).isdisjoint(item['rejected'])
    assert item['leaks'] == [] and item['mismatches'] == 0
    assert item['audit'] == str(item['created']) + ' new drafts. 3 approved locally. 1 rejected.'
    assert isinstance(item['suggestion'], str) and item['suggestion'].strip()
