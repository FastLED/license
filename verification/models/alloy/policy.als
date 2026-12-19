module policy
open rules

fun answer[q,a,b,c,d,e,f,g: Int]: Int {
    q = 30 => disclosure[a,b,c,86400] else evaluate[q,a,b,c,d,e,f,g,2592000]
}
