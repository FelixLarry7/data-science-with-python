# Data provenance and permitted use

*Data Science with Python* · Felix Larry Essilfie, PhD · First edition · 11 December 2026

For each file used in an applied case, start with its project and locate the input in the asset register. Take the source ID from that row to the rights register for the originating agency or author, the original publication and the terms. The same source can occur in several cases with different uses. In a citation, retain the original producer, work or dataset title, source vintage, identifier or URL, and the change described for the companion.

| Register | What it records |
|---|---|
| [Project evidence](project-evidence.csv) | Original question, population and dates, empirical or constructed evidence, access route and limits on inference for each case. |
| [Source rights](source-rights.csv) | All 48 case source and permission records plus chapter datasets and author-created materials. Source IDs are stable within this edition. |
| [Release assets](release-assets.csv) | SHA-256 fingerprint, byte size, row count where applicable, transformations and origin of each named analysis input, field-definition file or acquisition record. Per-project credits accompany the bundled WDI extract and UCI credit archive. |
| [Input vintages](input-vintages.csv) | Digests of identified source inputs for the reader who wishes to reconstruct the edition from source. The fingerprint verifies which particular file was used. |
| [Case variable dictionary](case-variable-dictionary.csv) | The 90 project field definitions, units, construction rules and missingness conventions. |
| [Chapter 13 provenance](ch13-provenance.md) | Source, date, monetary unit, unedited row handling and checksums for Engel’s Belgian records and the four-row teaching fixture. |

## What the cases establish

Seven cases answer the original empirical question on a named historical series or sample. These are P01, P03–P06, P09 and P10. P02 reconciles published person-level poverty indicators and uses a constructed threshold exercise. P07 reports Nigerian official yields and roster counts, and P08 reports published Nigerian round marginals with subgroup limits. P11 is a synthetic household-targeting experiment. P12 reconstructs Ghanaian published panel comparisons and separately analyses a Mexican randomised offer. Neither underpins a Ghanaian cutoff-effect estimate. An analyst who reruns an aggregate default is verifying the transformation from the distributed summaries. A row-level replication additionally needs the corresponding eligible source input.

## Source acquisition

| Case | Reader route and scope |
|---|---|
| P01 and P03 | Use the edition’s WDI extract and corrected South German Credit archive. Keep their original credits, CC BY 4.0 licence links and change notices when reusing either. |
| P02 and P11 | Consult the Ghana Statistical Service GLSS7 catalogue and follow the producer’s authenticated route for the files and proposed analysis. Verify consented use, permissible linkage and approved export conditions with the custodian. For targeting, secure the separately required applicant records and independent welfare measurements. |
| P04 | Obtain the Five Industry Portfolios monthly archive from Kenneth R. French’s Data Library. A newer CRSP-backed vintage may revise historical returns. Compare the checksum before interpreting differences in the historical backtest. |
| P05 and P06 | Download NHANES 2017–18 demographics and examination blood-pressure files from CDC/NCHS, or the 2022 MEPS HC-243 Stata download from AHRQ. Follow each provider’s public-use conditions and preserve its documented survey design. |
| P07 and P08 | Use the NBS/World Bank catalogues for the specified Nigerian wave or phase. Obtain any permissions applicable to the planting, harvest and design files or the round-specific NLPS household/item/selection files. Check data release, survey unit, eligibility and observation period before linking locally. |
| P09 and P10 | Obtain Online Retail II and Bank Marketing from their separate UCI records. Reproduce the named workbook or archive member, locked boundaries and source transformations. Their data notices remain CC BY 4.0. |
| P12, Ghana | The Transfer Project’s LEAP 1000 guidance specifies an approved application, data-use agreement and security pledge. Sensitive resources can require additional IRB approval and a security plan. Use only the authorised variables and locations. The public Ghana material contains report aggregates, methodology and a synthetic test. |
| P12, Mexico | Acquire the Lee–Shaikh journal replication extract under the data DOI cited in P12-S05. Its publisher records CC BY 4.0. Cite the deposit and the study, and identify the editorial transformations. The separate IFPRI catalogue has its own access terms and supplied no data to this analysis. |

Follow the individual source and terms links in [source-rights.csv](source-rights.csv). Access agreements apply to the analyst and proposed use. Retain account material, signed approvals, row-level files, participant keys and any private rerun results in the location authorised by the custodian. Check each allowed export against the agreement. When the matching source vintage or permissions are unavailable, record that limitation and retain the distinction between the distributed analysis and a new empirical result.

## Classroom and third-party material

MetricScholar Press permits free download and classroom use of its original companion materials and reserves other rights. The publisher’s decision is dated 11 December 2026. Dataset, software and typeface notices retain their own terms. [Publisher licence](../../LICENSE)

Original tables and figures identify underlying published or derived values. Citation of a report records where the figures came from. Full source reports, licensed microdata and third-party journal artwork must be obtained from the respective provider under the applicable terms. Each case includes local source notices and a field dictionary.

The web source includes six house font files covering DINish, EB Garamond, Raleway and Source Code Pro. The four SIL Open Font License notices travel in the same directory. Runtime Python and Quarto dependencies come from the locked package environment. [Typeface files and notices](../../website/assets/fonts)
