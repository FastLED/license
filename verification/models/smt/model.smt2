; issue 33. Input domains and output integers per protocol.md.
(set-logic QF_LIA)
(define-fun yes ((n Int)) Bool (= n 1))
(define-fun duty ((p Bool)) Int (ite p 2 0))
(define-fun due ((p Bool)(ok Bool)) Int (ite p (ite ok 3 4) 0))
; P1..P4, E1
(define-fun p3 ((dist Int)(commercial Int)(modified Int)) Bool
  (and (yes dist) (yes commercial) (yes modified)))
(define-fun education ((dist Int)(commercial Int)(modified Int)(edu Int)(product Int)) Int
  (ite (not (p3 dist commercial modified)) 0
    (ite (yes product) 2 (ite (= edu (- 1)) 7 (duty (not (yes edu)))))))
; T1, T2
(define-fun source ((v Int)(dist Int)(s1 Int)(s2 Int)) Int
  (let ((t (ite (= v 1) s1 s2)))
    (due (>= dist 0) (and (>= t 0) (<= t dist)))))
(define-fun remedy ((again Int)(notice Int)(cure Int)(written Int)) Int
  (ite (yes again) (ite (yes written) 8 9)
    (ite (< notice 0) 4
      (ite (<= notice cure (+ notice 2592000)) 8 9))))
; C1/C2, C3/C4 and C5/C6. The Boolean variable gives either
; publication, restored status, or distribution, respectively.
(define-fun jointly ((positive Int)(negative Int)(state Bool)) Bool
  (and (=> (yes positive) state) (=> (yes negative) (not state))))
(define-fun possible ((positive Int)(negative Int)(failure Int)) Int
  (ite (or (jointly positive negative true) (jointly positive negative false))
       11 failure))
; A1
(define-fun authority ((role Int)(approval Int)(secret Int)(sensitive Int)(trigger Int)) Int
  (ite (= role 2) (duty (yes trigger))
    (ite (or (yes secret) (yes sensitive)) 5
      (ite (< approval 0) 7 (ite (yes approval) 1 5)))))
; A3 and §11.6
(define-fun retained ((eligible Bool)(elected Int)(incompatible Int)) Bool
  (not (and eligible (yes elected) (yes incompatible))))
; §11.1 Materially Enables, Monetization Event (c). Retirement immaterial.
(define-fun internal ((modified Int)(material Int)(paid Int)) Int
  (ite (and (yes modified) (yes paid))
       (ite (< material 0) 7 (duty (yes material))) 0))
; H1 hypothetical
(define-fun release ((embargo Int)(lift Int)(pub Int)) Int
  (ite (yes embargo)
       (ite (< lift 0) (ite (< pub 0) 2 5)
            (ite (<= 0 pub (- lift 1)) 5 (due true (<= lift pub (+ lift 86400)))))
       (due true (= pub 0))))
(define-fun answer ((q Int)(a Int)(b Int)(c Int)(d Int)(e Int)(f Int)(g Int)) Int
  (ite (= q 1) (ite (<= 1 a 4) 1 0)
  (ite (= q 2) (due (yes a) (yes b))
  (ite (= q 3) (due (p3 a b c) (yes d))
  (ite (= q 4) (duty (p3 a b c))
  (ite (= q 5) (duty (yes a))
  (ite (= q 6) (education a b c d e)
  (ite (= q 7) (source a b c d)
  (ite (= q 8) (remedy a b c d)
  (ite (= q 9) (possible a b 6)
  (ite (= q 10) (possible b a 6)
  (ite (= q 11) (possible b a 10)
  (ite (= q 12) (authority a b c d e)
  (ite (= q 13) (due true (ite (yes c) (yes b) (yes d))) ; A2
  (ite (= q 14) (duty (and (or (not (yes a)) (yes b)) (retained true c d)))
  ; L7 scope fixed by coverage.md, in file order
  (ite (= q 15) (due (yes a) (yes b))
  (ite (= q 16) (ite (and (yes a) (not (yes b))) 5 0)
  (ite (= q 17) (ite (and (yes a) (yes b)) 9 0)
  (ite (= q 18) (due (and (yes a) (yes b)) (yes c))
  (ite (= q 19) (due (and (yes a) (yes b)) (or (yes c) (yes d)))
  (ite (= q 20) (due (and (yes a) (yes b)) (yes c))
  (ite (= q 21) (due (and (yes a) (yes b)) (yes c))
  ; §§2.7 vs 5.1, 11.1, 11.2, 11.3(a,c), 11.6, 11.7(a), Exhibit C, 11.7(b)
  (ite (= q 22) (ite (yes a) 7 0)
  (ite (= q 23) (internal a b c)
  (ite (= q 24) (ite (yes b) 2 (ite (yes a) 7 0))
  (ite (= q 25) (due (and (yes a) (yes b)) (and (yes c) (yes d) (yes e)))
  (ite (= q 26) (duty (retained (yes a) b c))
  (ite (= q 27) (due (yes a) (yes b))
  (ite (= q 28) (ite (yes a) 1 5)
  (ite (= q 29) 0
  (ite (= q 30) (release a b c)
  (- 1))))))))))))))))))))))))))))))))
