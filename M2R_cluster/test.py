import numpy as np
import matplotlib.pyplot as plt
import runge_kutta_multi as rkm

DT = 0.01
ITERS = 1500
t0 = 0.0

x_range = (-10, 10)
y_range = (-10, 10)

Np = 40

np.random.seed(123)

# 选靠近边界的点，这样圆轨迹会穿过 periodic boundary
x0 = np.random.uniform(-12 ,12, Np)
y0 = np.random.uniform(-12, 12, Np)

def u(t, x, y):
    return -y

def v(t, x, y):
    return x

hists = rkm.runge(t0, x0, y0, u, v, ITERS, DT)

colors = plt.cm.turbo(np.linspace(0, 1, len(hists)))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Without periodify
for i, hist in enumerate(hists):
    xs = [p[1] for p in hist]
    ys = [p[2] for p in hist]

    ax1.plot(xs, ys, linewidth=0.7, color=colors[i])

ax1.set_xlim(x_range)
ax1.set_ylim(y_range)
ax1.set_aspect("equal")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.set_title("Rotational field without periodify")

ax1.text(
    0.02,
    0.98,
    rf"$u=-y,\;v=x$" "\n"
    rf"$N_p={Np}$" "\n"
    rf"$\Delta t={DT}$" "\n"
    rf"$T={ITERS*DT}$",
    transform=ax1.transAxes,
    fontsize=10,
    verticalalignment="top",
    bbox=dict(facecolor="white", alpha=0.8)
)

# With periodify
for i, hist in enumerate(hists):
    periodic_hist = rkm.periodify(x_range, y_range, hist)

    for piece in periodic_hist:
        xs = [p[1] for p in piece]
        ys = [p[2] for p in piece]

        ax2.plot(xs, ys, linewidth=0.7, color=colors[i])

ax2.set_xlim(x_range)
ax2.set_ylim(y_range)
ax2.set_aspect("equal")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.set_title("Rotational field with periodify")

ax2.text(
    0.02,
    0.98,
    rf"$u=-y,\;v=x$" "\n"
    rf"$N_p={Np}$" "\n"
    rf"$\Delta t={DT}$" "\n"
    rf"$T={ITERS*DT}$",
    transform=ax2.transAxes,
    fontsize=10,
    verticalalignment="top",
    bbox=dict(facecolor="white", alpha=0.8)
)

plt.tight_layout()
plt.savefig("rk4_periodify_rotational_validation.png", dpi=300)
plt.show()