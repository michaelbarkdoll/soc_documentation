"""Check the final Result item from the Lab 06 solution."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['source'] == ('SIU' if case == 'live' else 'offline')
    held = case == 'fault'
    assert item['accepted'] == (['T101', 'T103'] if held else ['T101', 'T102', 'T103'])
    assert item['held'] == (['T102'] if held else [])
    assert item['attempts'] == 4
    assert item['receipts'] == ['T101/1', 'T102/2', 'T103/1']
    assert len(set(item['accepted'] + item['held'])) == 3
    assert isinstance(item['handoff'], str) and item['handoff'].strip()
    if case != 'live':
        assert item['handoff'] == ('Accepted T101, T103. Held T102.' if held
                                   else 'Accepted T101, T102, T103. Held none.')
