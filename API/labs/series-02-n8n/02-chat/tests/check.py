"""Check the single Result item from the solved workflow in Lab 02."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['mode'] == ('live' if case == 'live' else 'offline')
    assert item['ticket_id'] == 'T101'
    assert isinstance(item['tokens'], int) and item['tokens'] > 0
    assert isinstance(item['summary'], str) and item['summary'].strip()
    assert item['summary'].strip() != 'assistant'
    assert item['model']
    if case == 'fault':
        assert item['finish'] == 'length' and item['status'] == 'hold'
        assert item['summary'] == 'The printer pauses' and item['tokens'] == 66
        return
    assert item['finish'] == 'stop' and item['status'] == 'complete'
    if case == 'offline':
        assert item['summary'] == 'The printer pauses partway through a job.'
        assert item['tokens'] == 71
