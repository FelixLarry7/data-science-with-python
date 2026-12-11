# Crop productivity and adoption in Nigeria

**Decision product.** The extension note in `outputs/extension_note.md` combines an official maize-yield benchmark, documented seed-question eligibility and a constructed area-measurement sensitivity. Its diagram shows the four stages whose empirical retention requires matched records. The two verified roster totals (2,712 planting and 2,695 harvest maize records) cannot identify how many maize plots match. A blank matched count in the CSV means that it is unavailable.

## Reproduce the released analysis

Run `python projects/P07/run.py` from the casebook root, or use the absolute path to this script from any directory. The default requires only the Python standard library. It writes the decision note, public flow, release diagnostics, constructed sensitivity, summary and an original SVG. This mode uses no individual records.

| Source input | Scope |
| --- | --- |
| `data/public_margins.csv` | Unweighted NBS/World Bank dictionary counts for Wave 4, F28 planting crops, F70 field-crop harvest and F92 planting plot area. |
| `data/published_benchmarks.csv` | Five numbers in Tables 6.6, 6.10 and 6.11 of the NBS 2019 report. |
| `data/teaching_pairs.csv` | Eight invented plots paired within four communities. Their quantities and areas test mechanics; they establish no empirical Nigerian seed effect. |

The original survey's post-planting questionnaire, Section 11F, Q3b routes traditional/local seed straight to the later planting question. The improved-seed route asks Q3aa about certification. The 1,051 records in the improved category equal the total of certification yes, no and unknown. File frequencies alone cannot prove overlap at individual keys. The questionnaire provides independent routing evidence. Treating every structural certification skip as “no” would change the exposure and comparison.

## Run on authorised Wave 4 records

Use only a release for which access and analysis are already authorised. This package does not fetch the regulated household files or publish their contents. With the supplied Python runtime, run:

```sh
python projects/P07/run.py --raw-dir /private/ghs4 --out-dir /private/P07_results
```

The script searches under the supplied directory for exactly one copy of each of four original Stata files. Both source and destination should be in the controlled environment. Do not use different versions for different modules.

| Filename | Variables and role |
| --- | --- |
| `sect11f_plantingw4.dta` | `hhid plotid cropcode`, field/tree, pure stand, planted plot share, seed type and conditional certification. |
| `secta3i_harvestw4.dta` | Same three keys; harvest status and reason, completion, observed quantity, unit, physical condition and provider conversion factor. |
| `sect11a1_plantingw4.dta` | Unique household–plot key, GPS status and square metres, reported area and reported unit. |
| `secta_plantingw4.dta` | Unique household ID, `wt_wave4` (cross-section weight), `strata` and `cluster`. The long-panel weight would define another population. |

The primary rule restricts to maize code 1080, field crops, pure stands and the entire plot planted to maize. Keep the intersection of planting and harvest records. Retain shelled maize recorded as a completed harvest; use kilograms directly, grams divided by 1,000, or a supported local physical-unit code with the recorded positive conversion factor. Inputs in liquid units, unspecified units, green/unshelled grain and incomplete harvests fall outside the chosen analysis. The sole zero-harvest group consists of explicit no-harvest cases attributed to crop loss from drought, flood, pests, violence or theft. Deferred harvests remain missing. These restrictions deliberately produce a narrower population than the NBS published national benchmark.

For each seed group use the cross-section-weighted mean of plot-level kilograms per hectare. The alternative pooled ratio weights hectares: divide weighted total kilograms by weighted total area. For the primary comparison group 1 is improved seed and group 2 traditional seed. For the secondary comparison group 1 is certified and group 2 explicitly uncertified within improved plots. Neither conditional regression nor a causal adoption effect is claimed. Reported areas accept hectares, acres (0.40468564224 hectare) and square metres only. The code excludes heaps, ridges and stands unless an analyst implements authenticated local conversions. Repeat the two area conventions on precisely the same plots and on their separate available samples.

The analytic mean difference uses signed survey-weighted residuals within each group. Sum them within primary sampling units, retain zero domain contribution from other PSUs in the public-use household design, and use within-stratum between-PSU variation under a with-replacement approximation. Intervals use the number of PSUs minus strata as degrees of freedom. A singleton original stratum prevents the reported variance. The realised standard errors condition on observed adoption and measurement; they do not allow for unobserved selection.

The private rerun writes `authorised_sample_flow.csv`, `authorised_yield_contrasts.csv` and `authorised_selection_by_seed.csv`. Check the count of complete matched plots, the kg conversion distribution, outlying yields, differences in measured-area availability and each group's number of design clusters. The last two analysis files are controlled diagnostics until reviewed for small cells. No external or commercial permission is presumed for the raw files.

## Source and attribution

The latest checked World Bank catalogue identifies release NGA_2018_GHSP-W4_v04_M. The original report is dated December 2019; it may predate later release revisions. No current microdata result is called a reproduction of the 2019 report statistic. The NBS archive also lists a prior v03 release under a login. The two access routes and official documentation are listed below.

- NBS and World Bank. General Household Survey, Panel 2018–2019, Wave 4, identification and access conditions. https://microdata.worldbank.org/catalog/3557
- Official access, with login. https://microdata.worldbank.org/catalog/3557/get-microdata
- NBS prior-version access, with login. https://microdata.nigerianstat.gov.ng/index.php/catalog/81/get-microdata
- Source dictionary, including per-file item categories. https://microdata.worldbank.org/index.php/metadata/export/3557/json
- Post-planting agricultural questionnaire, Section 11F. https://microdata.worldbank.org/catalog/3557/download/47669
- Nigerian General Household Survey–Panel Wave 4 report, NBS and World Bank, 2019, Tables 6.6, 6.10, 6.11. https://nigerianstat.gov.ng/download/1030
