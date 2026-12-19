theory Policy imports Main begin

definition deadline :: "bool => bool => int" where
  "deadline due done = (if due then (if done then 3 else 4) else 0)"
definition duty :: "bool => int" where
  "duty due = (if due then 2 else 0)"
definition permit :: "int => int" where
  "permit act = (if act \<in> {1,2,3,4} then 1 else 0)"
definition publish :: "bool => bool => bool => bool" where
  "publish dist comm modified = (dist & comm & modified)"

lemma P1: "permit x = 1 \<longleftrightarrow> x = 1 | x = 2 | x = 3 | x = 4"
  by (auto simp: permit_def)
lemma P2: "deadline d kept = 4 \<longleftrightarrow> d & \<not>kept"
  by (auto simp: deadline_def)
lemma P3: "deadline (publish d c m) t = 4 \<longleftrightarrow> d & c & m & \<not>t"
  by (auto simp: deadline_def publish_def)
lemma P4: "duty (publish False c m) = 0"
  by (simp add: duty_def publish_def)
lemma pilot_joint:
  "\<exists>n s. deadline d n \<noteq> 4 & deadline (publish d c m) s \<noteq> 4"
  by (rule exI[of _ True], rule exI[of _ True], simp add: deadline_def)
lemma pilot_reachable:
  "deadline True n = (if n then 3 else 4)"
  "deadline (publish True True True) s = (if s then 3 else 4)"
  "duty (publish True True True) = 2"
  "duty (publish True False True) = 0"
  by (simp_all add: deadline_def publish_def duty_def)

definition education :: "bool => int => bool => int" where
  "education due edu product =
    (if \<not>due then 0 else if product then 2 else if edu = -1 then 7 else duty (edu = 0))"
lemma E1_decisive: "education due (-1) product = 7 \<longleftrightarrow> due & \<not>product"
  by (auto simp: education_def)
definition timing :: "int => int => int => int => int" where
  "timing v dist s1 s2 =
   (let s = (if v = 1 then s1 else s2)
    in deadline (dist >= 0) (s >= 0 & s <= dist))"
lemma T1_matching:
  "timing 1 d a b = timing 1 d a c"
  "timing 2 d a b = timing 2 d c b"
  "d >= 0 \<Longrightarrow> timing v d d d = 3"
  by (simp_all add: timing_def deadline_def)
definition cure :: "bool => int => int => bool => int" where
  "cure rep n t written =
    (if rep then (if written then 8 else 9)
     else if n < 0 then 4 else if n <= t & t <= n+2592000 then 8 else 9)"
lemma T2: "n >= 0 \<Longrightarrow> (cure False n t w = 8 \<longleftrightarrow> n <= t & t - n <= 2592000)"
  by (auto simp: cure_def)
lemma T2_boundary: "n >= 0 \<Longrightarrow> cure False n (n+2592000) w = 8"
  "n >= 0 \<Longrightarrow> cure False n (n+2592001) w = 9"
  by (simp_all add: cure_def)

text \<open>Realize one fact: publication (C1,C2), restored at day 31
(C4,C3), or distribution (C6,C5). Non-distribution admits a private witness.\<close>
definition jointly :: "bool => bool => bool" where
  "jointly pos neg = list_ex (\<lambda>x. (pos \<longrightarrow> x) & (neg \<longrightarrow> \<not>x)) [True,False]"
lemma witness_iff:
  "jointly pos neg \<longleftrightarrow> (\<exists>x. (pos \<longrightarrow> x) & (neg \<longrightarrow> \<not>x))"
  by (cases pos; cases neg; auto simp: jointly_def)
definition check_pair :: "int => bool => bool => int" where
  "check_pair fault pos neg = (if jointly pos neg then 11 else fault)"
lemma C1_C2: "check_pair 6 True True = 6" "check_pair 6 True False = 11"
  by (simp_all add: check_pair_def jointly_def)
lemma C3_C4: "check_pair 6 True True = 6" "check_pair 6 False True = 11"
  by (simp_all add: check_pair_def jointly_def)
lemma C5_C6: "check_pair 10 True True = 10" "check_pair 10 True False = 11"
  by (simp_all add: check_pair_def jointly_def)

definition agent :: "int => bool => bool => int" where
  "agent auth secret sensitive =
    (if secret | sensitive | auth = 0 then 5 else if auth = -1 then 7 else 1)"
definition displaced :: "bool => bool => bool => bool" where
  "displaced eligible elected incompatible = (eligible & elected & incompatible)"
definition tool :: "bool => int => bool => int" where
  "tool modified material paid =
    (if modified & paid then (if material = -1 then 7 else duty (material = 1)) else 0)"
definition sketch :: "bool => bool => int" where
  "sketch inc copied = (if copied then 2 else if inc then 7 else 0)"
definition patent :: "bool => int" where
  "patent omitted =
    (let scope = (0::int); termination = (if omitted then 9 else 0)
     in if scope = termination then scope else 7)"
lemma rc3_omission: "patent True = 7" "patent False = 0"
  by (simp_all add: patent_def)
lemma variant_A:
  "duty (\<not>displaced True True True) \<noteq> duty True"
  by (simp add: displaced_def duty_def)
lemma variant_B:
  "first < (sent::int) \<Longrightarrow> sent <= last_day \<Longrightarrow>
   deadline True (sent <= first) = 4 & deadline True (sent <= last_day) = 3"
  by (simp add: deadline_def)
lemma variant_C:
  "tool True 1 True = 2 & tool True 0 True = 0"
  by (simp add: tool_def duty_def)

definition disclosure :: "bool => int => int => int" where
  "disclosure embargo lift sent =
    (if \<not> embargo then deadline True (sent = 0)
     else if lift < 0 then (if sent < 0 then 2 else 5)
     else if sent < 0 then 4 else if sent < lift then 5
     else deadline True (sent <= lift + 86400))"

lemma H1:
  "disclosure False l s = disclosure False k s"
  "disclosure True (-1) s = (if s < 0 then 2 else 5)"
  "l >= 0 \<Longrightarrow> (disclosure True l s = 3 \<longleftrightarrow> l <= s & s - l <= 86400)"
  "l >= 0 \<Longrightarrow> (disclosure True l s = 5 \<longleftrightarrow> s >= 0 & s < l)"
  by (auto simp: disclosure_def deadline_def split: if_splits)

definition query :: "int => int => int => int => int => int => int => int => int" where
  "query q a b c d e f g =
   (if q = 1 then permit a
    else if q = 2 then deadline (a=1) (b=1)
    else if q = 3 then deadline (publish (a=1) (b=1) (c=1)) (d=1)
    else if q = 4 then duty (publish (a=1) (b=1) (c=1))
    else if q = 5 then duty (a=1)
    else if q = 6 then education (publish (a=1) (b=1) (c=1)) d (e=1)
    else if q = 7 then timing a b c d
    else if q = 8 then cure (a=1) b c (d=1)
    else if q = 9 then check_pair 6 (a=1) (b=1)
    else if q = 10 then check_pair 6 (b=1) (a=1)
    else if q = 11 then check_pair 10 (b=1) (a=1)
    else if q = 12 then (if a=1 then agent b (c=1) (d=1) else duty (e=1))
    else if q = 13 then deadline True (if c=1 then b=1 else d=1)
    else if q = 14 then duty ((a=0 | b=1) & \<not>displaced True (c=1) (d=1))
    else if q = 15 then deadline (a=1) (b=1)
    else if q = 16 then (if a=1 & b=0 then 5 else 0)
    else if q = 17 then (if a=1 & b=1 then 9 else 0)
    else if q = 18 then deadline (a=1 & b=1) (c=1)
    else if q = 19 then deadline (a=1 & b=1) (c=1 | d=1)
    else if q = 20 then deadline (a=1 & b=1) (c=1)
    else if q = 21 then deadline (a=1 & b=1) (c=1)
    else if q = 22 then patent (a=1)
    else if q = 23 then tool (a=1) b (c=1)
    else if q = 24 then sketch (a=1) (b=1)
    else if q = 25 then deadline (a=1 & b=1) (c=1 & d=1 & e=1)
    else if q = 26 then duty (\<not>displaced (a=1) (b=1) (c=1))
    else if q = 27 then deadline (a=1) (b=1)
    else if q = 28 then (if a=1 then 1 else 5)
    else if q = 29 then 0
    else if q = 30 then disclosure (a=1) b c
    else -1)"
definition run_row :: "integer list => integer" where
  "run_row xs = integer_of_int
    (case map int_of_integer xs of [q,a,b,c,d,e,f,g] => query q a b c d e f g | _ => -1)"
code_reflect Policy functions run_row
end
