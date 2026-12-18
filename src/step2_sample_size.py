from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

# настройки теста
p_base = 0.01785
mde = 0.005
alpha = 0.05
power = 0.8

p_new = p_base + mde

# "размер эффекта"
effect = proportion_effectsize(p_new, p_base)

# считаем, сколько пользователей нужно в КАЖДОЙ группе
n = NormalIndPower().solve_power(
    effect_size=effect,
    alpha=alpha,
    power=power,
    ratio=1,
    alternative="two-sided",
)

print(f"Размер эффекта: {effect:.4f}")
print(f"Нужно на группу: {n:.0f} пользователей")