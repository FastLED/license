------------------------------ MODULE Explore -------------------------------
EXTENDS Policy, TLC, FiniteSets, Sequences
Bit == 0..1
Tri == -1..1
Times == {-1,0,1,2}
Notices == {-1,0,1,100}
Cures == {-1,0,1,99,100,101,2592000,2592001,2592002,2592099,2592100,2592101}
Cases(q) ==
    CASE q = 1 -> {q} \X (1..5)
      [] q \in {2,9,10,11,15,16,17,24,27} -> {q} \X Bit \X Bit
      [] q \in {3,13,14,19} -> {q} \X Bit \X Bit \X Bit \X Bit
      [] q \in {4,18,20,21,26} -> {q} \X Bit \X Bit \X Bit
      [] q \in {5,22,29} -> {q} \X Bit
      [] q = 6 -> {q} \X Bit \X Bit \X Bit \X Tri \X Bit
      [] q = 7 -> {q} \X (1..2) \X (0..2) \X Times \X Times
      [] q = 8 -> {q} \X Bit \X Notices \X Cures \X Bit
      [] q = 12 -> {q} \X (1..2) \X Tri \X Bit \X Bit \X Bit
      [] q = 23 -> {q} \X Bit \X Tri \X Bit \X Bit
      [] q = 25 -> {q} \X Bit \X Bit \X Bit \X Bit \X Bit
      [] q = 28 -> {q} \X Tri
      [] q = 30 -> {q} \X Bit \X Times \X {-1,0,1,2,3,86399,86400,86401,86402,86403}
Pad(x) == [j \in 1..8 |-> IF j <= Len(x) THEN x[j] ELSE 0]
Outcomes(q) == {Verdict(Pad(x)) : x \in Cases(q)}
Expected(q) ==
    CASE q = 1 -> {0,1}
      [] q \in {2,3,15,18,19,20,21,25,27} -> {0,3,4}
      [] q \in {4,5,14,26} -> {0,2}
      [] q \in {6,23,24} -> {0,2,7}
      [] q \in {7,13} -> {3,4}
      [] q = 8 -> {4,8,9}
      [] q \in {9,10} -> {6,11}
      [] q = 11 -> {10,11}
      [] q = 12 -> {0,1,2,5,7}
      [] q = 16 -> {0,5}
      [] q = 17 -> {0,9}
      [] q = 22 -> {0,7}
      [] q = 28 -> {1,5}
      [] q = 29 -> {0}
      [] q = 30 -> {2,3,4,5}

ASSUME \A q \in 1..30 :
    /\ PrintT(<<"domain and outcomes",q,Cardinality(Cases(q)),Outcomes(q)>>)
    /\ Outcomes(q) = Expected(q)
ASSUME \A q \in 9..11, a,b \in Bit :
    /\ PrintT(<<"possible worlds",q,a,b,Worlds(q,a,b)>>)
    /\ (Worlds(q,a,b) = {} <=> a + b = 2)

VARIABLES row, result
Init == /\ row \in {Pad(x) : x \in UNION {Cases(q) : q \in 1..30}}
        /\ result = -1
Next == /\ result' = Verdict(row)
        /\ UNCHANGED row
Checks ==
    LET q == row[1]
        a == row[2]
        b == row[3]
        c == row[4]
        d == row[5]
    IN result = -1 \/
        /\ result \in Expected(q)
        /\ (q = 3 => ((result # 0) = (Verdict([row EXCEPT ![1] = 4]) = 2)))
        /\ (q = 6 => (result = 7 <=> a+b+c = 3 /\ d = -1 /\ row[6] = 0))
        /\ (q = 7 => result = Verdict([row EXCEPT ![6-a] = -1]))
        /\ (q = 8 /\ a = 0 /\ b >= 0 => (result = 8 <=> c \in b..(b+2592000)))
        /\ (q = 8 /\ a = 1 => (result = 8 <=> d = 1))
        /\ (q = 12 /\ a = 2 => result = Duty(row[6] = 1))
        /\ (q = 13 => result = Verdict([row EXCEPT ![2] = 1-a]))
        /\ (q = 23 => result = Verdict([row EXCEPT ![5] = 1-d]))
        /\ (q = 28 /\ a # 1 => result = 5)
        /\ (q = 30 /\ a = 0 => result = Check(TRUE,c = 0))
        /\ (q = 30 /\ a = 1 =>
            /\ (result = 2 <=> b = -1 /\ c = -1)
            /\ (result = 3 <=> b >= 0 /\ c \in b..(b+86400))
            /\ (result = 5 <=> c >= 0 /\ (b = -1 \/ c < b)))
=============================================================================
