% Cartesian product of all valid L1 and L2 inputs.
row(p1(A),1,A,0,0,0,0,0,0) :- A=1..5.
row(p2(D,N),2,D,N,0,0,0,0,0) :- D=0..1, N=0..1.
row(p3(D,C,M,T),3,D,C,M,T,0,0,0) :- D=0..1,C=0..1,M=0..1,T=0..1.
row(pub(D,C,M),4,D,C,M,0,0,0,0) :- D=0..1,C=0..1,M=0..1.
row(notice(D),5,D,0,0,0,0,0,0) :- D=0..1.
:- #count { I,V : answer(I,V) } != 35.
:- #count { A : answer(p1(A),1) } != 4.
:- not answer(p1(5),0).
:- not answer(p2(1,0),4).
:- not answer(p2(1,1),3).
:- not answer(p3(1,1,1,1),3).
:- not answer(p3(1,1,1,0),4).
:- not answer(pub(1,1,1),2).
:- not answer(notice(1),2).
% Verifying deadline and existence agree even on all nontriggers.
:- answer(pub(D,C,M),2), answer(p3(D,C,M,T),0).
:- answer(pub(D,C,M),0), answer(p3(D,C,M,T),V), V!=0.
:- answer(notice(D),2), answer(p2(D,N),0).
:- answer(notice(D),0), answer(p2(D,N),V), V!=0.
:- answer(pub(D,C,M),V), D*C*M=0, V!=0.
:- not answer(notice(0),0).
