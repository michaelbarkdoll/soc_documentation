"""Check the final Result item from the Lab 08 solution."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['source'] == ('SIU' if case == 'live' else 'offline')
    # Automated runs use the decision fixture. A person reviews the form separately.
    approved = case == 'offline'
    assert item['ticket_id'] == 'T102' and item['reviewer'] == 'fixture'
    assert item['draft'].strip().endswith('[F2]') and len(item['draft'].strip()) > 4
    assert item['created'] is True and item['drafts'] == 1
    assert item['decision'] == item['requested'] == ('approve' if approved else 'reject')
    assert item['outbox_ids'] == (['T102'] if approved else [])
    assert item['outbox'] == int(approved) and item['rejected'] == int(not approved)
    assert item['matches'] is True and item['conflict'] is False
