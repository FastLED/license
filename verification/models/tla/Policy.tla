------------------------------ MODULE Policy -------------------------------
EXTENDS Integers

Duty(trigger) == IF trigger THEN 2 ELSE 0
Check(trigger, met) == IF trigger THEN IF met THEN 3 ELSE 4 ELSE 0
P3(dist, paid, mod) == dist = 1 /\ paid = 1 /\ mod = 1
Survives(eligible, elected, incompatible) ==
    ~(eligible = 1 /\ elected = 1 /\ incompatible = 1)

\* T1 picks the source for exactly this version. T2 tests elapsed seconds.
Source(v, t1, t2) == <<t1,t2>>[v]
Timely(t, deadline) == t >= 0 /\ t <= deadline
Recovery(repeat, notice, cure, written) ==
    IF repeat = 1 THEN IF written = 1 THEN 8 ELSE 9
    ELSE IF notice < 0 THEN 4
    ELSE IF cure >= notice /\ cure - notice <= 2592000 THEN 8 ELSE 9

\* Possible worlds: published, restored at day 31, distributed, respectively.
Worlds(q, a, b) ==
    CASE q = 9 -> {p \in BOOLEAN : (a = 1 => p) /\ (b = 1 => ~p)}
      [] q = 10 -> {r \in BOOLEAN : (a = 1 => ~r) /\ (b = 1 => r)}
      [] q = 11 -> {d \in BOOLEAN : (a = 1 => ~d) /\ (b = 1 => d)}

Agent(auth, secret, sensitive) ==
    IF secret = 1 \/ sensitive = 1 \/ auth = 0 THEN 5
    ELSE IF auth = -1 THEN 7 ELSE 1

\* Pilot P1-P4, E1, T1-T2, C1-C6, A1-A3. See protocol.md for row schema.
Pilot(q, a, b, c, d, e) ==
    CASE q = 1 -> IF a \in 1..4 THEN 1 ELSE 0
      [] q = 2 -> Check(a = 1, b = 1)
      [] q = 3 -> Check(P3(a,b,c), d = 1)
      [] q = 4 -> Duty(P3(a,b,c))
      [] q = 5 -> Duty(a = 1)
      [] q = 6 -> IF ~P3(a,b,c) THEN 0
                  ELSE IF e = 1 THEN 2 ELSE IF d = -1 THEN 7 ELSE Duty(d = 0)
      [] q = 7 -> Check(b >= 0, Timely(Source(a,c,d), b))
      [] q = 8 -> Recovery(a,b,c,d)
      [] q \in 9..11 -> IF Worlds(q,a,b) # {} THEN 11 ELSE IF q = 11 THEN 10 ELSE 6
      [] q = 12 -> IF a = 1 THEN Agent(b,c,d) ELSE Duty(e = 1)
      [] q = 13 -> Check(TRUE, IF c = 1 THEN b = 1 ELSE d = 1)
      [] q = 14 -> Duty((a = 0 \/ b = 1) /\ Survives(1,c,d))

\* Narrow readings of the seven fragments in coverage.md.
Fragments(q, a, b, c, d) ==
    CASE q = 15 -> Check(a = 1, b = 1)
      [] q = 16 -> IF a = 1 /\ b = 0 THEN 5 ELSE 0
      [] q = 17 -> IF a = 1 /\ b = 1 THEN 9 ELSE 0
      [] q = 18 -> Check(a = 1 /\ b = 1, c = 1)
      [] q = 19 -> Check(a = 1 /\ b = 1, c = 1 \/ d = 1)
      [] q = 20 -> Check(a = 1 /\ b = 1, c = 1)
      [] q = 21 -> Check(a = 1 /\ b = 1, c = 1)

RC3(q, a, b, c, d, e) ==
    CASE q = 22 -> IF a = 1 THEN 7 ELSE 0  \* 2.7 vs 5.1
      [] q = 23 -> IF a = 0 \/ c = 0 THEN 0
                   ELSE IF b = -1 THEN 7 ELSE Duty(b = 1)  \* 11.1 includes retired tools
      [] q = 24 -> IF b = 1 THEN 2 ELSE IF a = 1 THEN 7 ELSE 0  \* 11.2
      [] q = 25 -> Check(a = 1 /\ b = 1, c = 1 /\ d = 1 /\ e = 1)  \* 11.3(a,c.ii)
      [] q = 26 -> Duty(Survives(a,b,c))  \* 11.6
      [] q = 27 -> Check(a = 1, b = 1)  \* 11.7(a)
      [] q = 28 -> IF a = 1 THEN 1 ELSE 5  \* Exhibit C, safe in-scope
      [] q = 29 -> 0  \* 11.7(b)

Disclosure(embargo,lift,sent) ==
    IF embargo = 0 THEN Check(TRUE, sent = 0)
    ELSE IF lift = -1 THEN IF sent = -1 THEN 2 ELSE 5
    ELSE IF sent = -1 THEN 4
    ELSE IF sent < lift THEN 5 ELSE Check(TRUE, sent - lift <= 86400)

Verdict(row) ==
    LET q == row[1]
    IN CASE q \in 1..14 -> Pilot(q,row[2],row[3],row[4],row[5],row[6])
         [] q \in 15..21 -> Fragments(q,row[2],row[3],row[4],row[5])
         [] q \in 22..29 -> RC3(q,row[2],row[3],row[4],row[5],row[6])
         [] q = 30 -> Disclosure(row[2],row[3],row[4])
=============================================================================
