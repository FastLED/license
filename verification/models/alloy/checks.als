module checks
open rules

assert Versions {
    all i,j: -1+0+1+2, t: 0+1+2 |
      evaluate[7,1,t,i,j,0,0,0,2] = evaluate[7,2,t,j,i,0,0,0,2]
}
assert Cure {
    all n: 0+1+2, t: -1+0+1+2+3+4+5, w: 0+1 | {
        evaluate[8,0,n,t,w,0,0,0,2] = ((t >= n and t <= add[n,2]) => 8 else 9)
        evaluate[8,0,-1,t,w,0,0,0,2] = 4
        evaluate[8,1,n,t,w,0,0,0,2] = (w = 1 => 8 else 9)
    }
}
assert Authority {
    all b: -1+0+1, c,d,e: 0+1 | {
        evaluate[12,2,b,c,d,e,0,0,2] = (e = 1 => 2 else 0)
        (evaluate[12,1,b,c,d,e,0,0,2] = 1) iff (b = 1 and c = 0 and d = 0)
    }
}
assert Materiality {
    all a,c: 0+1, b: -1+0+1 |
       evaluate[23,a,b,c,0,0,0,0,2] = evaluate[23,a,b,c,1,0,0,0,2]
}
check Versions for 6 Int expect 0
check Cure for 6 Int expect 0
check Authority for 6 Int expect 0
check Materiality for 6 Int expect 0
run CureWitness {some n,t: 0+1+2 | evaluate[8,0,n,t,0,0,0,0,2] = 8 and t = add[n,2]} for 6 Int expect 1

assert Embargo {
    all l: 0+1+2, p: -1+0+1+2+3+4+5 | {
        disclosure[0,l,p,2] = (p = 0 => 3 else 4)
        disclosure[1,-1,p,2] = (p = -1 => 2 else 5)
        disclosure[1,l,p,2] = ((p = -1 or p > add[l,2]) => 4 else p < l => 5 else 3)
    }
}
check Embargo for 6 Int expect 0
