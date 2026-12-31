import unittest
from itertools import combinations

from decoder import decode_lw, signals
from resolver import book, groups, resolve


class BookTests(unittest.TestCase):
    def test_smelter(self):
        builds, conflict = resolve(groups, book, {'s'})
        self.assertIsNone(conflict)
        self.assertCountEqual(builds, [
            {'s', 'b1', 'i1', 'p2'},
            {'s', 'b2', 'i2', 'p1'}
        ])

    def test_station(self):
        self.assertEqual(resolve(groups, book, {'s', 't'}), ([], (3, 5)))

    def test_all_subsets(self):
        for size in range(6):
            for ids in combinations(range(1, 6), size):
                rules = [book[i - 1] for i in ids]
                builds, _ = resolve(groups, rules, {'s', 't'})
                self.assertEqual(not builds, 3 in ids and 5 in ids, ids)

    def test_ban(self):
        result = resolve(groups, book, {'s'}, {'i1'})
        self.assertEqual(result, ([{'s', 'b2', 'i2', 'p1'}], None))

    def test_two_versions(self):
        self.assertEqual(resolve(groups, book, {'b1', 'b2'}), ([], ()))

    def test_other_book(self):
        rules = [lambda x: 'a' not in x or 'b' in x]
        result = resolve([('a',), ('b',)], rules, {'a'})
        self.assertEqual(result, ([{'a', 'b'}], None))


class DecoderTests(unittest.TestCase):
    def test_table(self):
        rows = [
            ('ADD', 0x00000033, '10000'),
            ('SUB', 0x40000033, '10000'),
            ('AND', 0x00007033, '10000'),
            ('OR', 0x00006033, '10000'),
            ('ADDI', 0x00000013, '10010'),
            ('LW', 0x00002003, '11010'),
            ('SW', 0x00002023, '00110'),
            ('BEQ', 0x00000063, '00001')
        ]
        for name, word, expected in rows:
            self.assertEqual(signals(word & 127), tuple(map(int, expected)), name)

    def test_word(self):
        result = decode_lw(0x00832283)
        self.assertEqual(result, ('LW x5, 8(x6)', (1, 1, 0, 1, 0)))

    def test_negative_offset(self):
        self.assertEqual(decode_lw(0xFFC32283)[0], 'LW x5, -4(x6)')

    def test_not_lw(self):
        with self.assertRaises(ValueError):
            decode_lw(0x00000033)


if __name__ == '__main__':
    unittest.main()
