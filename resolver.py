from itertools import combinations, product

groups = [('s',), ('t',), ('b1', 'b2'), ('i1', 'i2'), ('p1', 'p2')]
book = [
    lambda x: 's' not in x or (x & {'b1', 'b2'} and x & {'i1', 'i2'}),
    lambda x: 'b1' not in x or {'i1', 'p2'} <= x,
    lambda x: 'b2' not in x or {'i2', 'p1'} <= x,
    lambda x: not {'i2', 'p2'} <= x,
    lambda x: 't' not in x or {'b2', 'p2'} <= x
]


def resolve(groups, book, required, banned=()):
    choices = [[None, *group] for group in groups]
    builds = []
    for row in product(*choices):
        x = set(row) - {None}
        if required <= x and x.isdisjoint(banned):
            builds.append(x)

    def valid(ids):
        return [x for x in builds if all(book[i](x) for i in ids)]

    ids = range(len(book))
    answers = valid(ids)
    if answers:
        size = min(map(len, answers))
        return [x for x in answers if len(x) == size], None

    for size in range(len(book) + 1):
        for part in combinations(ids, size):
            if not valid(part):
                return [], tuple(i + 1 for i in part)


if __name__ == '__main__':
    first = {'s', 'b1', 'i1', 'p2'}
    second = {'s', 'b2', 'i2', 'p1'}
    a = resolve(groups, book, {'s'})
    b = resolve(groups, book, {'s', 't'})
    c = resolve(groups, book, {'s'}, {'i1'})
    assert a == ([first, second], None)
    assert b == ([], (3, 5))
    assert c == ([second], None)
    for builds, conflict in (a, b, c):
        print([sorted(x) for x in builds], conflict)
