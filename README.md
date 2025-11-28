# Comparación de Algoritmos de Optimización Local

**Autor:** José Pablo López Rodríguez - A01638911

## Descripción
Este proyecto implementa y compara tres algoritmos de búsqueda local para encontrar el máximo de la función compleja:
$$f(x) = -x^4 + 4x^3 - 10x^2 + 8x$$

El objetivo es visualizar cómo cada algoritmo navega el espacio de búsqueda.

## Algoritmos Implementados
1.  **Mejora Iterativa:** Se mueve a un vecino aleatorio solo si mejora el valor actual.
2.  **Hill-Climbing:** Evalúa todos los vecinos y siempre elige el que ofrece la mayor mejora (ascenso más pronunciado).
3.  **Simulated Annealing:** Permite movimientos que empeoran el resultado con una probabilidad que disminuye con el tiempo (Temperatura), permitiendo escapar de óptimos locales.

## Resultados del Experimento
Basado en la ejecución actual:

*   **Mejora Iterativa y Hill-Climbing:** Ambos algoritmos lograron escalar rápidamente hacia un pico local, alcanzando un valor máximo de **1.9375**. Se comportaron de manera "codiciosa" (greedy), buscando siempre subir.
*   **Simulated Annealing:** Debido a su alta temperatura inicial, aceptó varios movimientos que empeoraban el resultado (bajando a valores como -11.63). Esto demuestra su capacidad de **exploración**, sacrificando ganancia inmediata para investigar otras áreas del dominio, aunque en esta ejecución específica terminó con un valor máximo menor (-2.0625).

## Conclusión

**¿Cuál algoritmo llegó más cerca del óptimo global?**
En esta prueba, **Hill-Climbing y Mejora Iterativa** llegaron más cerca de un óptimo (valor 1.9375), superando al Simulated Annealing que se desvió explorando valles profundos.

**¿Cuál exploró más el espacio?**
**Simulated Annealing**. Fue el único que aceptó movimientos "malos" (que disminuían el valor de la función), permitiéndole visitar zonas del dominio (como $x=2.2$) que los otros algoritmos descartaron inmediatamente por no ser prometedoras a corto plazo.
