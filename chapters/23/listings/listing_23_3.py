from math import tanh

x, y = 0.6, -0.4
theta = (0.7, -0.2, 1.2)
direction = (2/3, -1/3, 2/3)
def loss(t):
    w, b, v = [a + t*d for a, d in zip(theta, direction)]
    return (v*tanh(w*x + b) - y)**2 / 2

w, b, v = theta
h = tanh(w*x + b)
e = v*h - y
a = e*v*(1 - h*h)
slope = sum(g*d for g, d in zip((a*x, a, e*h), direction))
for step in (1e-2, 1e-3, 1e-4):
    centred = (loss(step) - loss(-step)) / (2*step)
    print(f"step {step:.4f}: forward {centred:.8f}, "
          f"backward {slope:.8f}")
