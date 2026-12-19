import itertools
import json
import pathlib

import one
import two

root = pathlib.Path(__file__).parent
hidden = json.loads((root / "secret/hidden.json").read_text())
bits = [0, 1]
unk = [-1, 0, 1]
pub = [-1, 0, 99, 100, 101]
fields = """action
distributed preserved
distributed commercial modified timely
distributed commercial modified
distributed
distributed commercial modified education schoolProduct
version distribution source1 source2
repeat notice cure written
required forbidden
permanent automatic
exceptionRequiresPrivate distributionRequired
role authorized secret security trigger
rejected survives available alternate
subsidiary controlled elected incompatible
substantial notice
endorse permission
litigation qualifying
distributed containsCovered sameLicense
convey combined relink shared
conveyObject physical corresponding
modified remote offer
omittedNotice
modified material internalPaid toolRetired
ordinaryInclude copiedSource
modified monetized officialFork complete timely
eligible elected incompatible
sourceDistribution included
authorized
agentRead
embargo lifted publication""".splitlines()
ACTIONS = ["use", "copy", "modify", "distribute", "endorse"]


def scenario(row, level, names, blind):
    q, a, b, c, d, *_ = row
    first, second = one.answer(row), two.answer(row)
    if first != second and not (q == 13 and (a, b, c) == (0, 0, 1)):
        raise ValueError((row, first, second))
    events = []
    version = a if q == 7 else 1

    def add(action, t, v=version):
        if t >= 0:
            events.append(dict(action=action, t=t, version=v))

    if q == 7:
        add("distribution", b)
        add("source", c, 1)
        add("source", d, 2)
    if q == 8:
        add("notice", b)
        add("cure", c)
    if q == 30:
        add("lifted", b)
        add("publication", c)
    actor = "operator"
    if q in (28, 29) or (q == 12 and a == 1):
        actor = "agent"
    if q == 14 and a:
        actor = "subsidiary"
    facts = dict(zip(names.split(), row[1 : 1 + len(names.split())], strict=True))
    action = (
        ACTIONS[a - 1]
        if q == 1
        else {
            7: "distribute",
            8: "reinstate",
            12: "publish",
            13: "report",
            14: "distribute",
            16: "endorse",
            17: "file",
            19: "convey",
            20: "convey",
            21: "interact",
            22: "omit",
            23: "monetize",
            24: "include",
            26: "elect",
            28: "publish",
            29: "read",
            30: "publish",
        }.get(q, "evaluate")
    )
    return dict(
        id=f"{'hidden' if blind else 'grid'}-{len(cases)}",
        level=level,
        q=q,
        actor=actor,
        action=action,
        version=version,
        events=sorted(events, key=lambda e: e["t"]),
        facts=facts,
        row=row,
        expected=second,
        blind=blind,
    )


cases = []
for q, names in enumerate(fields, 1):
    level = next(i for i, n in enumerate([0, 1, 5, 6, 8, 11, 14, 21, 29, 30]) if q <= n)
    axes = [bits for _ in names.split()]
    if q == 1:
        axes = [range(1, 6)]
    if q == 6:
        axes[3] = unk
    if q == 7:
        axes = [[1, 2], [100], pub, pub]
    if q == 8:
        axes = [bits, [-1, 100], [-1, 99, 100, 2505700, 2592100, 2592101, 2678500], bits]
    if q == 12:
        axes[:2] = [[1, 2], unk]
    if q == 23:
        axes[1] = unk
    if q == 28:
        axes = [unk]
    if q == 30:
        axes = [bits, [-1, 100], [-1, 0, 99, 100, 86500, 86501]]
    rows = [[q, *x, *([0] * (7 - len(x)))] for x in itertools.product(*axes)]
    for row in rows:
        cases.append(scenario(row, level, names, False))
    for row in hidden:
        if row[0] == q:
            cases.append(scenario(row, level, names, True))
print(json.dumps(cases, separators=(",", ":")))
