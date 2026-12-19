"""Synthetic protocol only. Original RC3 at 0b03e5660da1e860c1173d0d593eba95a5b104e6."""


def answer(row):
    q, a, b, c, d, e, f, g = row

    def deadline(trigger, done):
        if not trigger:
            return 0
        return 3 if done else 4

    if q == 1:
        return int(a in (1, 2, 3, 4))
    if q == 2:
        return deadline(a, b)
    if q == 3:
        return deadline(a and b and c, d)
    if q == 4:
        return 2 if a and b and c else 0
    if q == 5:
        return 2 if a else 0
    if q == 6:
        if not (a and b and c):
            return 0
        if e or d == 0:
            return 2
        return 7 if d == -1 else 0
    if q == 7:
        source = c if a == 1 else d
        return deadline(b >= 0, 0 <= source <= b)
    if q == 8:
        if a:
            return 8 if d else 9
        if b == -1:
            return 4  # An existing violation persists, without termination.
        return 8 if b <= c <= b + 2592000 else 9
    if q in (9, 10):
        return 6 if a and b else 11
    if q == 11:
        return 10 if a and b else 11
    if q == 12:
        if a == 2:
            return 2 if e else 0
        if c or d or b == 0:
            return 5
        return 7 if b == -1 else 1
    if q == 13:
        # An accepted official report is sufficient. Rejection needs survival.
        return deadline(True, (not a or b) if c else d)
    if q == 14:
        return 0 if (a and not b) or (c and d) else 2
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
        # §2.7 excludes §11.7(a) as a patent condition. §5.1 nevertheless
        # terminates rights for any noncompliance. Scope needs review.
        return 7 if a else 0
    if q == 23:
        # §11.1(c) and Materially Enables include retired internal tools
        # when substantial in producing a later monetized offering.
        if not a or not c:
            return 0
        return 7 if b == -1 else 2 * b
    if q == 24:
        # §§1.10(b), 11.2 cover actual copying. An ordinary include raises
        # the source file vs preprocessed output question for API callers.
        if b:
            return 2
        return 7 if a else 0
    if q == 25:
        # §11.3(a),(c)(ii) require complete timely source in the upstream
        # fork for this version given the sole mechanism in this fixture.
        return deadline(a and b, c and d and e)
    if q == 26:
        # §§3.3, 11.6 displace conflicting restrictions for an eligible
        # recipient's elected distribution of this copy.
        return 0 if a and b and c else 2
    if q == 27:
        # §11.7(a) requires the complete notice on source distribution.
        return deadline(a, b)
    if q == 28:
        # Exhibit C explicitly directs withholding if unclear or absent,
        # reinforced by ai-policy.toml authorization_required_before_publication.
        return 1 if a == 1 else 5
    if q == 29:
        # §11.7(b) and ai-policy.toml exclude party status by mere reading.
        return 0
    if q == 30:
        if not a:
            return deadline(True, c == 0)
        if b == -1:
            return 2 if c == -1 else 5
        if 0 <= c < b:
            return 5
        return deadline(True, b <= c <= b + 86400)
    raise ValueError(q)
