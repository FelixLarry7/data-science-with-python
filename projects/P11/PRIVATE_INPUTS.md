# P11. Private linked-household evaluation

Use this route inside the analyst’s approved local environment after obtaining permission for the welfare, intake and geographic data. The packaged mode, `python projects/P11/run.py`, continues to reproduce the synthetic teaching study. A private run writes one aggregate JSON file alongside the analyst's input, inside `results/`. No identifiers, household predictions, ranks or selection lists are written.

## Establish the analysis before scoring

Define the eligible population and extract one record per household. Align all three features to the information available before the household's application. Record the latest availability time of those three values. The date on which a subsequent response was entered into a database may differ from the date on which the decision maker could know it. Document the precise occupancy definition, the roof categories encoded as one, and the reference destination and mode for travel time. For an authorised historical simulation, record how a retrospective application cutoff is justified.

Construct the independent welfare file without reference to the predictors, invitations or model outputs. The outcome is strictly real annual consumption per adult equivalent below **GH¢1,314 at 2012/13 prices**, the GLSS7 upper-line specification used in P02. A household exactly at the line is coded zero. Align household membership, the producer’s spatial/temporal adjustment and welfare reference period first. This analysis evaluates a proxy against actual measured consumption supplied by the analyst. Enforcing separate files and time stamps cannot establish that a reported measurement is genuine; its lineage must be documented. [GSS GLSS7 catalogue](https://microdata.statsghana.gov.gh/index.php/catalog/97) · [GSS poverty report](https://web.archive.org/web/20240526151815/https://www2.statsghana.gov.gh/docfiles/publications/GLSS7/Poverty%20Profile%20Report_2005%20-%202017.pdf)

Preassign each geography to one of the three splits independently of observed performance. Comparable geographic IDs must denote entire areas, including across regional boundaries if codes are reused. Any household observed repeatedly belongs to a single frozen household grain. Before freezing, record exclusions, the linking rule and how all eligible households obtained independent welfare valuations. If welfare is only observed for people already selected, the resulting restricted-cohort error rates cannot identify exclusion in all applicants.

## Input files

Place the following three UTF-8 CSVs in a private directory outside the public projects tree. Use these exact headings.

| File | Header |
|---|---|
| `intake.csv` | `household_id,area_id,residence,household_weight,feature_as_of,application_time,occupancy_count,roof_indicator,walk_minutes` |
| `welfare.csv` | `household_id,real_consumption` |
| `areas.csv` | `area_id,split` |

The keys in the two household files must match one-to-one. Every represented area must occur once in the area plan. Allowed splits are `train`, `validation` and `test`. Residence must be `rural` or `urban`. Occupancy is a positive integer, the roof indicator is zero or one and walking time is nonnegative minutes. The household survey weight must be positive; this is a household-unit comparison. The three named features are the only model inputs. Settlement is an audit grouping, household ID is a tie key, area is a blocking key, weight is a design variable, and consumption is the outcome. The program rejects duplicate keys, extra columns, missing data, non-finite values, incompatible units and features available at or after application. Supply ISO-8601 timestamps with UTC offsets where same-day order matters. Date-only values are interpreted at midnight UTC.

Freeze the eligible files, split plan, coverage fractions and definitions in `manifest.json` before model fitting or holdout inspection. Record the private source mapping and release-specific exclusion counts separately. For each input obtain the digest using `sha256sum` or Python’s `hashlib.sha256(Path(name).read_bytes()).hexdigest()`. Replace every angle-bracketed entry below with the actual corresponding information.

```json
{
  "release_id": "<non-identifying project and input version>",
  "welfare_source": "<authorised independent welfare file, variable, derivation and reference period>",
  "welfare_unit": "GHS per adult equivalent per year",
  "price_basis": "2012/13",
  "poverty_line": 1314.0,
  "line_source": "<documented GSS GLSS7 upper-line reference>",
  "weight_source": "<household-level survey weight and release>",
  "eligibility": "<eligible universe, record grain and exclusions>",
  "geography_definition": "<area identifier, scope and unique coding rule>",
  "split_protocol": "<how complete geographic groups were assigned before evaluation>",
  "tie_salt": "<fixed value chosen before examining outcomes>",
  "feature_definitions": {
    "occupancy_count": "<pre-application occupancy measure and date>",
    "roof_indicator": "<pre-application coding and date>",
    "walk_minutes": "<pre-application destination, measurement rule and date>"
  },
  "coverage_fractions": [0.15, 0.25, 0.35],
  "input_sha256": {
    "intake.csv": "<64 hex characters>",
    "welfare.csv": "<64 hex characters>",
    "areas.csv": "<64 hex characters>"
  }
}
```

## Run and interpret the separate comparisons

From the companion root run `python projects/P11/run.py --raw-dir /private/linked-cohort` with the locked environment. Output is `/private/linked-cohort/results/targeting_evaluation.json`. Repeating a successful run atomically replaces that aggregate file. An unsuccessful evaluation does not replace it. Before releasing private aggregate tables apply the rules for the specific data agreement, including any cell-size requirements. No Ghanaian performance result is shipped with the adapter.

Both rules use training, validation and test groups fixed before fitting. On training data alone, the program standardises the three features and fits penalised logistic candidates. Weighted validation log loss selects their inverse penalty from 0.1, 1 and 10. The reference rule gives two points for the specified roof indicator and one for occupancy of at least four. The holdout remains untouched during selection.

For each precommitted fraction q, the integer invitation capacity is floor(q × number of households). The `exact_test_budget` comparison invites this many held-out households under *each* rule. It compares like-for-like administrative capacity. Ranking uses only held-out features, and tied scores are resolved by a SHA-256 ordering computed from the fixed salt and household key. The key and hash remain private in memory. Equal headcounts can represent different total survey weight.

The `validation_cutoff` comparison answers a separate transfer question. From validation scores only, find the boundary score and fraction of its exact ties needed to reproduce that split’s integer capacity. Freeze these values and apply them without seeing holdout labels. All scores above the boundary are accepted. Among equal holdout scores, take floor(fraction × number tied) in the predetermined order. The realised holdout count can differ from its nominal capacity. Zero validation places freeze a select-none policy. These evaluations must not be pooled or used to select a winner retrospectively.

Each rule, budget and policy yields separate all-household, urban and rural counts and weighted confusion cells. Exclusion uses all positive weight, inclusion error uses all invited weight, and `loss_3fn_plus_fp` uses the full group weight. A zero denominator gives JSON `null`. The held-out weights describe the linked cohort. Broader Ghanaian inference would need a defensible inclusion/verification design and survey-aware uncertainty. Eligibility and measured outcomes for appeal filers would also be required to estimate appeals empirically.

Run `python projects/P11/self_test_private.py` to exercise the adapter independently of any protected material. It creates and removes a fabricated input directory, checks an independently tallied welfare denominator, equal budgets and subgroup arithmetic, reverses row order, changes only holdout labels and verifies that development choices do not move. It also rejects overlapping area assignments, repeated household IDs, post-application features, extra predictors, missing welfare matches and a digest mismatch.
