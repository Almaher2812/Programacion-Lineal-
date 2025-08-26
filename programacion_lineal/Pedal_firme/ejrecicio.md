# Optimización de Producción en una Panadería  

> **Problema:**  
    Situacion Didactica 3.0 - Taller de Bicicletas 'Pedal Firme'

    Un taller fabrica bicicletas de montaña y bicicletas urbanas. Cada bicicleta de montaña requiere 4
    horas de ensamble y 3 horas de pintura. Cada bicicleta urbana requiere 2 horas de ensamble y 5
    horas de pintura. El taller dispone de 200 horas de ensamble y 180 horas de pintura por mes. La
    ganancia es de $60 por bicicleta de montaña y $55 por bicicleta urbana. Determine cuántas
    bicicletas de cada tipo debe fabricar para maximizar la ganancia.
---

## Enunciado del Problema  

- **Bicicletas de Montaña**:  
  - 4 horas de ensamble  
  - 3 horas de pintura  
  - Ganancia: **$60 por bicicleta**  

- **Bicicleta Urbana**:  
  - 2 horas de ensamble  
  - 5 horas de pintura 
  - Ganancia: **$55 por bicicleta**  

- **Recursos disponibles por semana**:  
  - 200 horas de ensamble 
  - 180 horas de pintura

Se desea encontrar la **combinación óptima de panes** para maximizar la ganancia.  

---

## Planteamiento Matemático  

Se definen las variables:  
- `x` = número de bicicletas de montaña
- `y` = número de bicicletas urbanas

**Función objetivo (ganancia):**  

\[
Z = 60x + 55y
\]

**Sujeto a las restricciones:**  

$$
\begin{aligned}
4x + 2y &\le 200 &&\text{(Montaña)}\\
3x + 5y &\le 180 &&\text{(Urbana)}\\
x &\ge 0,\quad  y\ge 0
\end{aligned}
$$  

---

## Implementación en Python  

El siguiente código resuelve el problema usando `scipy.optimize.linprog` para obtener la solución óptima, y `matplotlib` para graficar la región factible y el punto óptimo:  

```python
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

```
## Grafica 

despues de que se realizan todos los calculos respectivos el codigo genera una grafica donde nos mostrara el punto de **produccion optimo** para este caso

![Gráfica óptima](../programacion_lineal/Assets/Figure_1.png)

podemos observar el punto en el cual el optimo la producion 

### resultado de la terminal
``` bash 
Bicicletas Montaña: 50
Bicicletas Urbanas: 36
Ganancia máxima: $4980.00
```
y con el resultado de la terminal podemos ver que la **ganancia maxima** es de $4980. 