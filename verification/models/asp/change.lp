test(0,99,0,3).
test(0,1,1,4).
test(0,-1,-1,4).
test(1,-1,-1,2).
test(1,-1,0,5).
test(1,0,-1,4).
test(1,8,7,5).
test(1,8,8,3).
test(1,8,86408,3).
test(1,8,86409,4).
test(1,2147483646,2147483647,3).
row(h(E,L,P),30,E,L,P,0,0,0,0) :- test(E,L,P,_).
:- test(E,L,P,V), not answer(h(E,L,P),V).
