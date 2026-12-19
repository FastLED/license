------------------------------ MODULE Variants ------------------------------
EXTENDS Policy, TLC
\* A, Section 11.6. r means the incompatible restriction still binds.
A(elected, altered) ==
    {r \in BOOLEAN : (elected => ~r) /\ (elected => (r = altered)) /\ (~elected => r)}

\* B, Section 11.3(a). Two local dates, same version. Evaluate after both.
B(first, last, source, altered) == Timely(source, IF altered THEN last ELSE first)

\* C, Section 11.1. A substantial modified internal tool, paid output.
C(retired, altered) == Duty(~(retired /\ altered))

ASSUME /\ PrintT(<<"11.6", A(TRUE,FALSE), A(TRUE,TRUE)>>)
       /\ A(TRUE,FALSE) = {FALSE} /\ A(TRUE,TRUE) = {}
       /\ A(FALSE,FALSE) = A(FALSE,TRUE)
       /\ PrintT(<<"11.3(a)", B(1,3,2,FALSE), B(1,3,2,TRUE)>>)
       /\ ~B(1,3,2,FALSE) /\ B(1,3,2,TRUE)
       /\ \A day \in 1..3 : B(day,day,2,FALSE) = B(day,day,2,TRUE)
       /\ PrintT(<<"11.1", C(TRUE,FALSE), C(TRUE,TRUE)>>)
       /\ C(TRUE,FALSE) = 2 /\ C(TRUE,TRUE) = 0
       /\ C(FALSE,FALSE) = C(FALSE,TRUE)

VARIABLE i
Init == i = 0
Next == UNCHANGED i
=============================================================================
