"""Independent engineering expectations for the frozen comparison slices."""


def answer(row):
    q, a, b, c, d, e, f, g = row

    def deadline(applies, compliant):
        if not applies:
            return 0
        return 3 if compliant else 4

    if q == 1:
        return int(a in (1, 2, 3, 4))
    if q == 2:
        return deadline(a, b)
    if q == 3:
        return deadline(a and b and c, d)
    if q in (4, 6):
        if not (a and b and c):
            return 0
        if q == 6 and not e:
            if d == -1:
                return 7
            if d:
                return 0
        return 2
    if q == 5:
        return 2 if a else 0
    if q == 7:
        published = c if a == 1 else d
        return deadline(b >= 0, 0 <= published <= b)
    if q == 8:
        if a:
            return 8 if d else 9
        if b < 0:
            return 4
        return 8 if 0 <= c - b <= 2592000 else 9
    if q in (9, 10):
        return 6 if a and b else 11
    if q == 11:
        return 10 if a and b else 11
    if q == 12:
        if a == 2:
            return 2 if e else 0
        if c or d or b == 0:
            return 5
        return 7 if b < 0 else 1
    if q == 13:
        # Survival of complete public material decides regardless of rejection.
        return deadline(True, b if c else d)
    if q == 14:
        return 2 if (not a or b) and not (c and d) else 0
    if q == 15:
        return deadline(a, b)
    if q == 16:
        return 5 if a and not b else 0
    if q == 17:
        return 9 if a and b else 0
    if q in (18, 20, 21):
        return deadline(a and b, c)
    if q == 19:
        return deadline(a and b, c or d)
    if q == 22:
        # RC3 §2.7 expressly excludes §11.7(a) from patent conditions.
        # §5.1 terminates rights for any noncompliance without a carveout.
        # The omission alone leaves the interaction unresolved.
        return 7 if a else 0
    if q == 23:
        # §11.1(c) and Materially Enables retain a retired development
        # tool in scope for a later paid offering. §11.3 requires modification.
        if not (a and c):
            return 0
        return 7 if b < 0 else 2 * b
    if q == 24:
        # §§1.10(b),11.2 capture copying. Ordinary inclusion leaves open
        # whether the relevant file is the sketch or preprocessed unit.
        if b:
            return 2
        return 7 if a else 0
    if q == 25:
        # §11.3(a),(c)(ii) requires timely complete source on an official
        # fork with exact base in this sole-mechanism scenario.
        return deadline(a and b, c and d and e)
    if q == 26:
        # §11.6 displaces only incompatible terms after a permitted election.
        return 0 if a and b and c else 2
    if q == 27:
        # §11.7(a) requires a complete notice with covered source.
        return deadline(a, b)
    if q == 28:
        # Exhibit C and [notice] require affirmative authorization.
        # Unclear approval explicitly leads to withholding publication.
        return 1 if a == 1 else 5
    if q == 29:
        # §11.7(b) excludes party status by reading alone.
        return 0
    if q == 30:
        if not a:
            return deadline(True, c == 0)
        if b < 0:
            return 2 if c < 0 else 5
        if 0 <= c < b:
            return 5
        return deadline(True, b <= c <= b + 86400)
    raise ValueError(q)
