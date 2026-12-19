% One ground id per input record. id can also be a symbolic test term.
#defined row/9.
query(I,Q) :- row(I,Q,_,_,_,_,_,_,_).
% P1 permission. Silence does not imply prohibition.
v(I,1) :- row(I,1,1..4,_,_,_,_,_,_).
% P2, P3 at deadline, P4 by absence of distribution.
due(I) :- row(I,2,1,_,_,_,_,_,_).
done(I) :- row(I,2,_,1,_,_,_,_,_).
due(I) :- row(I,3,1,1,1,_,_,_,_).
done(I) :- row(I,3,_,_,_,1,_,_,_).
v(I,2) :- row(I,4,1,1,1,_,_,_,_).
v(I,2) :- row(I,5,1,_,_,_,_,_,_).
% E1
v(I,2) :- row(I,6,1,1,1,0,_,_,_).
v(I,2) :- row(I,6,1,1,1,_,1,_,_).
v(I,7) :- row(I,6,1,1,1,-1,0,_,_).
% T1, T2. Subtraction avoids overflow at high notice times.
due(I) :- row(I,7,_,D,_,_,_,_,_), D>=0.
source(I,1,S) :- row(I,7,_,_,S,_,_,_,_).
source(I,2,S) :- row(I,7,_,_,_,S,_,_,_).
done(I) :- row(I,7,V,D,_,_,_,_,_), source(I,V,S), S>=0, S<=D.
restored(I) :- row(I,8,1,_,_,1,_,_,_).
restored(I) :- row(I,8,0,N,C,_,_,_,_), N>=0, C>=N, C-N<=2592000.
v(I,8) :- restored(I).
v(I,4) :- row(I,8,0,-1,_,_,_,_,_).
v(I,9) :- row(I,8,0,N,_,_,_,_,_), N>=0, not restored(I).
v(I,9) :- row(I,8,1,_,_,_,_,_,_), not restored(I).
% C1-C6. Enumerate possible truth values for publication, continued
% termination on day 31, and distribution in a scoped exception.
choice(I,0..1) :- query(I,9..11).
excluded(I,0) :- row(I,9,1,_,_,_,_,_,_).
excluded(I,1) :- row(I,9,_,1,_,_,_,_,_).
excluded(I,0) :- row(I,10,1,_,_,_,_,_,_).
excluded(I,1) :- row(I,10,_,1,_,_,_,_,_).
excluded(I,1) :- row(I,11,1,_,_,_,_,_,_).
excluded(I,0) :- row(I,11,_,1,_,_,_,_,_).
witness(I,X) :- choice(I,X), not excluded(I,X).
v(I,11) :- witness(I,_).
v(I,6) :- query(I,9..10), not witness(I,_).
v(I,10) :- query(I,11), not witness(I,_).
% A1-A3
v(I,5) :- row(I,12,1,0,_,_,_,_,_).
v(I,5) :- row(I,12,1,_,1,_,_,_,_).
v(I,5) :- row(I,12,1,_,_,1,_,_,_).
v(I,1) :- row(I,12,1,1,0,0,_,_,_).
v(I,7) :- row(I,12,1,-1,0,0,_,_,_).
v(I,2) :- row(I,12,2,_,_,_,1,_,_).
due(I) :- query(I,13).
done(I) :- row(I,13,_,1,1,_,_,_,_).
done(I) :- row(I,13,_,_,0,1,_,_,_).
displaced(I) :- row(I,14,_,_,1,1,_,_,_).
v(I,2) :- row(I,14,0,_,_,_,_,_,_), not displaced(I).
v(I,2) :- row(I,14,1,1,_,_,_,_,_), not displaced(I).
% L7 in coverage.md order
due(I) :- row(I,15,1,_,_,_,_,_,_).
done(I) :- row(I,15,_,1,_,_,_,_,_).
v(I,5) :- row(I,16,1,0,_,_,_,_,_).
v(I,9) :- row(I,17,1,1,_,_,_,_,_).
due(I) :- row(I,18,1,1,_,_,_,_,_).
done(I) :- row(I,18,_,_,1,_,_,_,_).
due(I) :- row(I,19,1,1,_,_,_,_,_).
done(I) :- row(I,19,_,_,1,_,_,_,_).
done(I) :- row(I,19,_,_,_,1,_,_,_).
due(I) :- row(I,20,1,1,_,_,_,_,_).
done(I) :- row(I,20,_,_,1,_,_,_,_).
due(I) :- row(I,21,1,1,_,_,_,_,_).
done(I) :- row(I,21,_,_,1,_,_,_,_).
% RC3. Q22 requires review of 2.7 vs 5.1.
v(I,7) :- row(I,22,1,_,_,_,_,_,_).
% 11.1, 11.3. Retirement is irrelevant to existing material use.
v(I,2) :- row(I,23,1,1,1,_,_,_,_).
v(I,7) :- row(I,23,1,-1,1,_,_,_,_).
% 1.10(b), 11.2
v(I,2) :- row(I,24,_,1,_,_,_,_,_).
v(I,7) :- row(I,24,1,0,_,_,_,_,_).
% 11.3(a),(c)(ii)
due(I) :- row(I,25,1,1,_,_,_,_,_).
done(I) :- row(I,25,_,_,1,1,1,_,_).
% 11.6, 11.7(a), Exhibit C. Q29 silent per 11.7(b).
displaced(I) :- row(I,26,1,1,1,_,_,_,_).
v(I,2) :- query(I,26), not displaced(I).
due(I) :- row(I,27,1,_,_,_,_,_,_).
done(I) :- row(I,27,_,1,_,_,_,_,_).
v(I,1) :- row(I,28,1,_,_,_,_,_,_).
v(I,5) :- row(I,28,-1..0,_,_,_,_,_,_).

v(I,3) :- due(I), done(I).
v(I,4) :- due(I), not done(I).
answer(I,V) :- v(I,V).
answer(I,0) :- query(I,1..29), not v(I,_).
:- query(I,_), #count { V: answer(I,V) } != 1.
#show answer/2.

% H1 hypothetical. No silent outcome. Use elapsed seconds after lifting.
due(I) :- row(I,30,0,_,_,_,_,_,_).
done(I) :- row(I,30,0,_,0,_,_,_,_).
v(I,2) :- row(I,30,1,-1,-1,_,_,_,_).
v(I,5) :- row(I,30,1,-1,P,_,_,_,_), P>=0.
lifted(I,L,P) :- row(I,30,1,L,P,_,_,_,_), L>=0.
v(I,5) :- lifted(I,L,P), P>=0, P<L.
due(I) :- lifted(I,_,-1).
due(I) :- lifted(I,L,P), P>=L.
done(I) :- lifted(I,L,P), P>=L, P-L<=86400.
