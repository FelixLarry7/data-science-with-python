import statsmodels.api as sm
from dsp_ch13.data import load_inputs
from dsp_ch13.model import design

field, _ = load_inputs("data")
X = design(field.income / 100)
ols = sm.OLS(field.foodexp, X).fit()
hc3 = ols.get_robustcov_results(cov_type="HC3",
                                use_t=True)
print(hc3.params.round(2), hc3.bse.round(2))
