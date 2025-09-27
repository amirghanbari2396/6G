import numpy as np
import matplotlib.pyplot as plt

# تنظیمات شبیه سازی
time = np.arange(0, 24, 0.5)  # شبیه سازی 24 ساعت با بازه نیم ساعته

# تولید انرژی خورشیدی (kW)
solar = np.maximum(0, 50*np.sin(np.pi*(time-6)/12))

# تولید انرژی بادی (kW)
wind = 20 + 10*np.sin(np.pi*time/12) + np.random.normal(0, 2, len(time))

# بارهای مصرفی (Base + Shiftable Load)
base_load = 30 + 5*np.sin(np.pi*time/12)
shiftable_load = 15 + 5*np.sin(np.pi*(time-4)/12)

# ذخیره ساز (باتری)
battery_capacity = 100  # kWh
battery = np.zeros(len(time))
battery_charge = 0
battery_efficiency = 0.95

# الگوریتم ساده مدیریت انرژی (شارژ/دشارژ باتری)
net_generation = solar + wind - (base_load + shiftable_load)
battery_action = []

for i in range(len(time)):
    if net_generation[i] > 0:
        # شارژ باتری با کارایی
        charge = min(net_generation[i], battery_capacity - battery_charge) * battery_efficiency
        battery_charge += charge
        battery[i] = battery_charge
        battery_action.append(charge)
    else:
        # دشارژ باتری برای جبران کسری
        discharge = min(-net_generation[i], battery_charge)
        battery_charge -= discharge
        battery[i] = battery_charge
        battery_action.append(-discharge)

# رسم نمودارها
plt.figure(figsize=(12,6))
plt.plot(time, solar, label='Solar Generation (kW)')
plt.plot(time, wind, label='Wind Generation (kW)')
plt.plot(time, base_load + shiftable_load, label='Total Load (kW)')
plt.plot(time, battery, label='Battery State of Charge (kWh)')
plt.xlabel('Time (hours)')
plt.ylabel('Power / Energy')
plt.title('Microgrid Simulation: Generation, Load, and Battery SOC')
plt.legend()
plt.grid(True)
plt.show()
