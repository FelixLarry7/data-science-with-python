from math import exp, log1p, tanh

def evaluate(w):
    z = 2 * w - .1
    h = tanh(z)
    s = -.8 * h + .2
    p = 1 / (1 + exp(-s))
    tape = [[], [(0, 2)], [(1, 1 - h*h)], [(2, -.8)],
            [(3, p - 1)]]
    adjoint = [0.] * len(tape)
    adjoint[-1] = 1.
    for node in reversed(range(len(tape))):
        for parent, local in tape[node]:
            adjoint[parent] += adjoint[node] * local
    return log1p(exp(-s)), adjoint[0]

w, eps = .3, 1e-5
plus, _ = evaluate(w + eps)
minus, _ = evaluate(w - eps)
loss, derivative = evaluate(w)
central = (plus - minus) / (2 * eps)
assert abs(central - derivative) < 1e-8
print(f"{loss:.6f}", f"{derivative:.6f}", f"{central:.6f}")
