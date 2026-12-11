# Five-industry portfolio audit inputs

The edition uses Kenneth R. French’s Five Industry Portfolios and the September 2026 CRSP vintage. The provider archive is available directly at https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/5_Industry_Portfolios_CSV.zip. Data definitions and the copyright notice naming Eugene F. Fama and Kenneth R. French appear at https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_5_ind_port.html. A public download was available, and the checked provider pages did not grant explicit permission to redistribute raw series. Obtain the file directly for uses permitted to you. No reader download occurs automatically.

The edition ships four products of the project’s own analysis.

| File | Contents |
| --- | --- |
| frozen_exceedances.csv | One month label and two binary model-breach diagnostics per month. |
| frozen_quarterly.csv | Quarterly counts and sums of model forecasts, pinball losses, and historical expected shortfall. Divide a quarterly sum by its count for the within-quarter mean. |
| frozen_tail_histograms.csv | Binned counts of 2,000 final-window tail estimates per measure and block length. Each bin unit is 25 basis points. |
| source_vintage.json | Provenance, source-file digest, dated inclusion counts and final December 2024 forecast. |

The no-argument program recomputes tables and resamples paired monthly flags. To fit all 300 chronological forecasts and generate the within-window bootstrap results from the source file, use the raw option documented in the decision brief. Later releases can revise earlier returns. The default evidence contains no industry return series.
