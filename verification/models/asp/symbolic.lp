% Search for violations with arbitrary assignments, allowing one model
% per valuation in the baseline. Re-run with -c search=1 for counterexamples.
#const search=0.
1 { bit(K,0..1) } 1 :- K=1..4.
row(x,3,D,C,M,T,0,0,0) :- bit(1,D),bit(2,C),bit(3,M),bit(4,T).
row(y,4,D,C,M,0,0,0,0) :- bit(1,D),bit(2,C),bit(3,M).
row(z,6,D,C,M,-1,T,0,0) :- bit(1,D),bit(2,C),bit(3,M),bit(4,T).
bad :- bit(1,0), answer(x,V), V!=0.
bad :- answer(x,4), bit(4,1).
bad :- answer(x,3), bit(4,0).
bad :- answer(y,0), answer(z,V), V!=0.
bad :- answer(y,2), bit(4,1), not answer(z,2).
bad :- answer(y,2), bit(4,0), not answer(z,7).
:- search=1, not bad.
#show bit/2.
