theory Bridge imports CJ_DDL Policy begin

text \<open>A duty needs a feasible witness under the CJ axioms. Joint
satisfaction is a separate check, since ax_5c itself requires overlap.\<close>
lemma feasible:
  assumes "ob X Y"
  shows "\<exists>w. X w & Y w"
proof (rule ccontr)
  assume "\<not> (\<exists>w. X w & Y w)"
  then have eq: "\<forall>w. (Y w & X w) = (False & X w)" by auto
  have iff: "ob X Y = ob X (\<lambda>_. False)"
    by (rule ax_5b[THEN spec, THEN spec, THEN spec, THEN mp, OF eq])
  from iff assms ax_5a[THEN spec, of X] show False by simp
qed

lemma contrary:
  assumes "ob X P" and "ob X (\<lambda>w. \<not>P w)"
  shows "(\<exists>w. X w & P w) & (\<exists>w. X w & \<not>P w)
    & \<not>ob X (\<lambda>w. P w & \<not>P w) & \<not>jointly True True"
  using feasible[OF assms(1)] feasible[OF assms(2)]
    feasible[of X "\<lambda>w. P w & \<not>P w"] by (auto simp: jointly_def)

lemma pilot_aggregation:
  assumes "ob X N" "ob X S" "X w" "N w" "S w"
  shows "ob X (\<lambda>w. N w & S w)"
  by (rule ax_5c[THEN spec, THEN spec, THEN spec, THEN mp],
      intro conjI, rule exI[of _ w], simp_all add: assms)
end
