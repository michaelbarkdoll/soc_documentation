"""Check the single Result item from the solved workflow in Lab 01."""


def check(item, case):
    assert case in ('offline', 'fault', 'live')
    assert item['mode'] == ('live' if case == 'live' else 'offline')
    assert item['model'] == 'Qwen4-35B-A3B-128K'
    assert isinstance(item['available'], int) and item['available'] > 0
    if case == 'fault':
        assert item['status'] == 'unavailable'
        assert item['question'] == '' and item['available'] == 2
        return
    assert item['status'] == 'ready' and item['ticket_id'] == 'T101'
    assert isinstance(item['question'], str) and item['question'].strip()
    if case == 'offline':
        assert item['available'] == 3
        assert item['question'] == 'Does the printer pause during every job or only long documents?'
