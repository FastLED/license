# B blind findings

RC3 findings persist except for §11.3(a). The latest monetization event now
sets the date, disagreeing with the first-event deadline in ai-policy.toml and
creating tension with §11.3(f). For events on local days 1 and 3 of one version,
a complete official fork on day 2 passes the changed date comparison and fails
RC3. Variants.B checks this distinction. It does not infer retroactive permission.
A single event masks the change. Q25's preclassified timely bit alone cannot
detect it. Restore the earliest date to avoid a moving deadline.
