module rules
open pilot

fun disclosure[restricted,lift,sent,day: Int]: Int {
    restricted = 0 => (sent = 0 => 3 else 4) else
    sent = -1 => (lift = -1 => 2 else 4) else
    (lift = -1 or sent < lift) => 5 else
    sub[sent,lift] <= day => 3 else 4
}

fun evaluate[q,a,b,c,d,e,f,g,window: Int]: Int {
    q <= 6 => pilotAnswer[q,a,b,c,d,e] else
    q = 7 => (let src = (a = 1 => c else d) |
        (src >= 0 and src <= b) => 3 else 4) else
    q = 8 => (a = 1 => (d = 1 => 8 else 9) else
        b = -1 => 4 else (c >= b and sub[c,b] <= window) => 8 else 9) else
    q <= 11 => consistency[q,a,b] else
    q = 12 => (a = 2 => (e = 1 => 2 else 0) else
        (c = 1 or d = 1 or b = 0) => 5 else b = -1 => 7 else 1) else
    q = 13 => checkDuty[2,(c = 1 => b else d)] else
    q = 14 => (((a = 1 and b = 0) or (c = 1 and d = 1)) => 0 else 2) else
    q = 15 => checkDuty[(a = 1 => 2 else 0),b] else
    q = 16 => ((a = 1 and b = 0) => 5 else 0) else
    q = 17 => ((a = 1 and b = 1) => 9 else 0) else
    q = 18 => checkDuty[((a = 1 and b = 1) => 2 else 0),c] else
    q = 19 => checkDuty[((a = 1 and b = 1) => 2 else 0),((c = 1 or d = 1) => 1 else 0)] else
    q = 20 => checkDuty[((a = 1 and b = 1) => 2 else 0),c] else
    q = 21 => checkDuty[((a = 1 and b = 1) => 2 else 0),c] else
    q = 22 => (a = 1 => 7 else 0) else
    q = 23 => ((a = 0 or c = 0 or b = 0) => 0 else b = -1 => 7 else 2) else
    q = 24 => (b = 1 => 2 else a = 1 => 7 else 0) else
    q = 25 => checkDuty[((a = 1 and b = 1) => 2 else 0),((c = 1 and d = 1 and e = 1) => 1 else 0)] else
    q = 26 => ((a = 1 and b = 1 and c = 1) => 0 else 2) else
    q = 27 => checkDuty[(a = 1 => 2 else 0),b] else
    q = 28 => (a = 1 => 1 else 5) else
    q = 29 => 0 else -1
}
