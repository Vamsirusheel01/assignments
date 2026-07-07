invalid = {
    '1name': 'starts with a digit',
    'first-name': 'contains hyphen',
    'class': 'reserved keyword',
    'my var': 'contains space',
    'def': 'reserved keyword',
}
print('Invalid names and reasons:')
for name, reason in invalid.items():
    print(name, ':', reason)
