import numpy as np
import statsmodels.api as sm

d = sm.datasets.randhie.load_pandas().data
X = sm.add_constant(d[["idp"]])
y = d["mdvis"]
fam = sm.families
models = [(fam.Binomial(), y.gt(0)),
          (fam.Binomial(link=fam.links.Probit()), y.gt(0)),
          (fam.Poisson(), y), (fam.NegativeBinomial(alpha=1), y)]
for family, target in models:
    fit = sm.GLM(target.astype(float), X, family=family).fit()
    print(family.link.__class__.__name__, fit.converged,
          round(fit.params["idp"], 4))
