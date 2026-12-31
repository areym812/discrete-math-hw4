from decoder import decode_lw
from resolver import book, groups, resolve


def show(title, required, banned=()):
    print(title)
    builds, conflict = resolve(groups, book, required, banned)
    if conflict is not None:
        print('Конфликт правил', *conflict)
    for build in builds:
        print(*sorted(build))


if __name__ == '__main__':
    show('smelter', {'s'})
    show('smelter и station', {'s', 't'})
    show('smelter без inserter 1.0', {'s'}, {'i1'})
    command, bits = decode_lw(0x00832283)
    print(command)
    print(*bits)
