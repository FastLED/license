row(pair(Q,A,B),Q,A,B,0,0,0,0,0) :- Q=9..11,A=0..1,B=0..1.
:- #count { I : witness(I,_) } != 9.
:- witness(pair(Q,1,1),_).
:- not answer(pair(9,1,1),6).
:- not answer(pair(10,1,1),6).
:- not answer(pair(11,1,1),10).
#show witness/2.
#show excluded/2.
