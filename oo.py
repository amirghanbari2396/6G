import numpy as np
import matplotlib.pyplot as plt

# شبیه‌سازی داده‌های تولید و مصرف
T = 24  # تعداد ساعت
solar = np.clip(np.sin(np.linspace(0, np.pi, T)) * 50, 0, 50)  # تولید خورشیدی
wind = np.random.uniform(10, 30, T)  # تولید بادی تصادفی
load = np.clip(40 + 10*np.sin(np.linspace(0, 2*np.pi, T)), 0, 100)  # بار مصرفی

# ذخیره‌ساز
battery_capacity = 50
battery = np.zeros(T)
battery_state = 25  # حالت اولیه باتری

# الگوریتم ساده DRL (Policy Gradient / Q-learning ساده)
# اینجا به صورت تصمیم ساده شبیه‌سازی شده:
for t in range(T):
    net_generation = solar[t] + wind[t]
    demand = load[t]
    
    # تصمیم DRL: ابتدا انرژی مازاد به باتری، کمبود از باتری
    if net_generation > demand:
        excess = net_generation - demand
        charge = min(excess, battery_capacity - battery_state)
        battery_state += charge
    else:
        deficit = demand - net_generation
        discharge = min(deficit, battery_state)
        battery_state -= discharge
    
    battery[t] = battery_state

# نمایش نتایج
plt.figure(figsize=(12,6))
plt.plot(solar, label='Solar Generation')
plt.plot(wind, label='Wind Generation')
plt.plot(load, label='Load')
plt.plot(battery, label='Battery State')
plt.xlabel('Hour')
plt.ylabel('Energy (kWh)')
plt.title('Simple Microgrid DRL Simulation')
plt.legend()
plt.grid(True)
plt.show()
