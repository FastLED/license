module pilot

fun checkDuty[duty, complied: Int]: Int {
    duty = 2 => (complied = 1 => 3 else 4) else duty
}

fun publish[dist, commercial, modified, edu, product: Int]: Int {
    (dist = 0 or commercial = 0 or modified = 0) => 0 else
    (edu = 0 or product = 1) => 2 else
    edu = -1 => 7 else 0
}

fun pilotAnswer[q,a,b,c,d,e: Int]: Int {
    q = 1 => (a in 1+2+3+4 => 1 else 0) else
    q = 2 => checkDuty[(a = 1 => 2 else 0),b] else
    q = 3 => checkDuty[publish[a,b,c,0,0],d] else
    q = 4 => publish[a,b,c,0,0] else
    q = 5 => (a = 1 => 2 else 0) else
    publish[a,b,c,d,e]
}

// C1-C2 x means published; C3-C4 x means terminated at day 31;
// C5-C6 x means private. Each pair demands opposite polarities.
fun possible[a,b: Int]: set Int {
    {x: 0+1 | (a = 1 implies x = 1) and (b = 1 implies x = 0)}
}
fun consistency[q,a,b: Int]: Int {
    some possible[a,b] => 11 else (q = 11 => 10 else 6)
}

assert Pilot {
    (all a: 1+2+3+4+5 | pilotAnswer[1,a,0,0,0,0] = (a = 5 => 0 else 1))
    all a,b,c,d,e: 0+1 | {
        pilotAnswer[2,a,b,0,0,0] = (a = 0 => 0 else b = 1 => 3 else 4)
        pilotAnswer[5,a,0,0,0,0] = (a = 1 => 2 else 0)
        let trigger = (a = 1 and b = 1 and c = 1) | {
            pilotAnswer[3,a,b,c,d,0] = (trigger => (d = 1 => 3 else 4) else 0)
            pilotAnswer[4,a,b,c,0,0] = (trigger => 2 else 0)
            let yes = pilotAnswer[6,a,b,c,1,e], noEdu = pilotAnswer[6,a,b,c,0,e] | {
                pilotAnswer[6,a,b,c,d,e] = ((trigger and (d = 0 or e = 1)) => 2 else 0)
                pilotAnswer[6,a,b,c,-1,e] = (yes = noEdu => yes else 7)
            }
        }
    }
}
check Pilot for 4 Int expect 0
run Nonvacuous {some a,b,c: 0+1 | pilotAnswer[4,a,b,c,0,0] = 2} for 4 Int expect 1
run C1C2 {consistency[9,1,1] = 11} for 5 Int expect 0
run C1Control {consistency[9,1,0] = 11} for 5 Int expect 1
run C3C4 {consistency[10,1,1] = 11} for 5 Int expect 0
run C3Control {consistency[10,0,1] = 11} for 5 Int expect 1
run C5C6 {consistency[11,1,1] = 11} for 5 Int expect 0
run C6Control {consistency[11,0,1] = 11} for 5 Int expect 1
