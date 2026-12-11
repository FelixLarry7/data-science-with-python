from dsp_ch13.data import load_inputs
from dsp_ch13.model import design, qr_fit

data, _ = load_inputs("data")
X = design(data.income / 100)
fit = qr_fit(X, data.foodexp)
key = data.index[fit.cook.argmax()]
keep = data.index != key
other = qr_fit(X[keep], data.foodexp[keep])
print(key, round(fit.beta[1], 2),
      round(other.beta[1], 2))
