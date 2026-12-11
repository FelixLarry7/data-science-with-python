# Offline targeting audit card

**Decision.** Retain the reproducible comparison for training. The synthetic learned rule gives lower weighted loss at all three inspected capacities, while its 30-place settlement exclusion gap crosses the predeclared 20-percentage-point distributional review threshold. No model or applicant ranking is authorised for operational use by this exercise.

| What was checked | Locked result | Decision consequence |
|---|---|---|
| Population separation | 360 training, 120 validation and 120 test households in 18, 6 and 6 disjoint artificial areas | Report results for the fixed synthetic test cohort |
| Welfare label and eligible features | Reference label simulated separately. Predictors are crowding, roof indicator and walking time | Validate actual observation dates and welfare construction before any real comparison |
| Model choice | Validation log loss 0.615289, 0.614071, 0.613976 for inverse penalties 0.1, 1 and 10 | The 10 setting was frozen before evaluation; no test-set retuning |
| Main error trade-off | At 30 places, learned versus points loss 0.740 versus 0.810; weighted exclusion 64.5% versus 69.9% | Specify a defensible cost ratio and capacity before comparing methods |
| Geographical concentration | Learned urban exclusion 89.7%, rural 53.1%; points urban 79.3%, rural 65.6% | Escalate the 36.5-point learned gap; examine access explanations and holdout size |
| Measurement drift | A uniform +15 minutes raises mean prediction from 33.08% to 36.54%; reference rate 31.00%; identical selected set | The 5-point calibration review trigger is crossed only after the perturbation |
| Rule ties | The points rule fills 14 of 32 records tied at the cutoff; 22 invitations overlap across the two 30-place rules | Disclose a contestable tie policy and check sensitivity to it |

**Access to remedy.** The synthetic appeal path holds 30 total assessment places fixed and varies the number reserved for people who request reconsideration. The opportunity to appeal and the final position under ordinary eligibility review would be separate matters in a real programme. Columns below refer to the learned rule.

| Reserved | Direct invitations | Simulated requests | Appeal appointments | Still awaiting an appeal appointment | Triage cost units |
|---:|---:|---:|---:|---:|---:|
| 0 | 30 | 19 | 0 | 19 | 475 |
| 3 | 27 | 21 | 3 | 18 | 525 |
| 6 | 24 | 21 | 6 | 15 | 525 |

All three schedules cost 3,300 illustrative appointment-planning units, computed as 300 common units plus 100 per appointment. Triage is separately costed at 25 illustrative units per filed request, even for people awaiting assessment. At reserve three, the additional hypothetical cost is 525 and the combined planning scenario is 3,825 units. This excludes transfer costs and the full staffing cost of substantive review. The fixed filing draw is an accounting exercise and cannot estimate real appeal demand or take-up.

**Operational evidence still needed.** Obtain authorised survey and intake data, document missing applicants, use geographically blocked external evaluation, and validate both the welfare threshold and labels. Offer accessible written, oral and assisted filing, acknowledge receipt, verify case facts with an independent reviewer and communicate the remedy or further route. The responsible agency would need to cost the service, monitor time to resolution by settlement, record unresolved corrections, and guard against tying ordinary access to a model score. An independent prospective cohort including noninvitees is required to estimate errors among people the queue may never reach.

Run `python projects/P11/run.py` from the companion root. The budget, subgroup and appeals CSV files and the full aggregate calibration and area-influence results provide exact machine-readable evidence for the figures above.

An authorised analyst may run the separate private-input comparison described in [PRIVATE_INPUTS.md](PRIVATE_INPUTS.md). It produces an aggregate evaluation for the supplied cohort and leaves the teaching results above intact.
