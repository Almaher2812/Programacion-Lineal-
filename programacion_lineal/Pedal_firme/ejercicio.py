import numpy as np
import matplotlib.pyplot as plt



x = np.linspace(0, 40, 200)

y1 = 40 - 2*x          
y2 = 30 - x            


plt.plot(x, y1, label="2x + y ≤ 40")
plt.plot(x, y2, label="x + y ≤ 30")


y_region = np.minimum(y1, y2)
y_region = np.maximum(y_region, 0)

plt.fill_between(x, 0, y_region, color="skyblue", alpha=0.4, label="Región factible")


interseccion = (10, 20)


p1 = (0, 30)   
p2 = (20, 0)   
p3 = (40, 0)   


for p in [interseccion, p1, p2]:
    plt.plot(p[0], p[1], "ro")
    plt.text(p[0]+0.5, p[1]+0.5, f"{p}")

plt.xlim(0, 40)
plt.ylim(0, 40)
plt.xlabel("x = Bicicletas de montaña")
plt.ylabel("y = Bicicletas de paseo")
plt.title("Región factible - Fábrica de bicicletas 🚲")
plt.legend()
plt.grid(True)
plt.show()
