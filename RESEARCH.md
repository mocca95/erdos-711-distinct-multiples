# Erdős 711 · cuaderno de investigación

## Elección y alcance

El 23 de diciembre de 2026 tanto [el catálogo](https://erdosproblemaday.com/) como [los datos de teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) daban como abiertos 710–714. Descarté el [710](https://hexagonmath.org/pdf/2611.00754v1) por la prueba formalizada de su equivalente asintótico. El [712](https://erdosproblemaday.com/problem/712) incluye la densidad de Turán del tetraedro. El [713](https://erdosproblemaday.com/problem/713) se interpreta para grafos con dos o más aristas. El [714](https://erdosproblemaday.com/problem/714) pide la cota inferior de orden n^(2−1/r) para K(r,r). Elegí el [711](https://erdosproblemaday.com/problem/711), que permite contrastar construcciones aritméticas y cotas de incidencia.

Para enteros n ≥ 1 y m, sea f(n,m) el menor entero L para el que existen enteros a₁,…,aₙ distintos dos a dos, con m < aₖ < m+L y k | aₖ para cada k. Se pide demostrar maxₘ f(n,m) ≤ n^(1+o(1)), o refutarlo. La pregunta adicional sobre la divergencia de maxₘ f(n,m) − f(n,n) fue resuelta por [van Doorn](https://math.colgate.edu/~integers/aa7/aa7.pdf). Usaré F(n)=maxₘ f(n,m)−1, contando enteros en un bloque. La periodicidad módulo mcm(1,…,n) hace equivalentes los inicios enteros y los positivos. El criterio de Hall pide que toda subfamilia de divisores cubra al menos tantos enteros como miembros tenga.

## Estado de la literatura y plan inicial

- [Chen y Korsky, v2](https://arxiv.org/abs/2607.26450), lema 2.1 y teoremas 1.1–1.3. La cota superior es n^(4/3+o(1)). La inferior para primos es n exp((log(2)/2−o(1))log n/log log n).
- [Shin](https://github.com/La5u/erdos-711) obtiene O(n^(4/3)/(log(2n))^(1/3)) para todos los divisores. [Transferencia a primos](https://itsdavis.com/solved-conjectures/results/erdos-711-distinct-multiples/transfer/). [Intento revisado el 21 de diciembre](https://erdosproblemaday.com/submission/z8dwud).
- [Kakeya aritmético de longitud polinómica](https://github.com/1337isnot1337/solved-conjectures/issues/1381). Los primos admiten cualquier residuo inicial por el teorema chino del resto. Esto impide presuponer comienzos regulares de las progresiones.

Primera vía. En una obstrucción con s pasos y longitud K el recuento de caminos de tres aristas da orden s K³ por abajo y s² n^o(1) por arriba. Buscar restricciones adicionales que exploten las proyecciones simultáneamente. Segunda vía. Investigar si se puede ahorrar la pérdida del número de vueltas al levantar los residuos cuadráticos en el argumento inferior. Los cálculos finitos servirán para detectar fallos y medir pérdidas.

## Primeras deducciones

Trabajar con inicios forzados en [1,p] impedía escoger un primorial mucho mayor que n. Tomar el representante b_p cerca del centro del intervalo de H enteros y admitir j negativos permite usar Q casi de tamaño H. Un cizallamiento común aleatorio f(d) ↦ f(d) + T d + B (mod Q) da un coste medio por pareja (j,x) igual a la densidad media de la imagen de f(d)+jd. Para A < p ≤ n el número de índices j relevantes para x está acotado por 1 + Q/A + |x−(H+1)/2|(1/A−1/n). La primera estimación con Q−1 en vez de Q no justificaba todos los redondeos. En el lema 2 se usa el intervalo semiabierto centrado de longitud Q.

Para q^a se ramifica por el primer dígito x, con imagen baja x²+jx y copias independientes en los dígitos superiores con desplazamiento aleatorio. Los pares de ramas se solapan con probabilidad producto. En la raíz se suprime el dígito 0 porque los pasos son primos mayores que q. Se estudió la incidencia acumulada de las potencias al optimizar log Q. Precedentes del método modular en [Green–Ruzsa, §5](https://arxiv.org/abs/1712.02108) y [Chen–Korsky, §5](https://arxiv.org/abs/2607.26450). Véase también [Dhar](https://arxiv.org/abs/2110.14889) para Kakeya sobre anillos.

La proyección de los enteros a distintos cuerpos finitos por restos no produce rectas sobre un único cuerpo. Desarrollar en dígitos en una misma base tampoco funciona directamente por los acarreos. Otra vía que se exploró consistía en trasladar los pasos d a primos d+t. La posición u se transforma en u+jt y puede dividirse en K posiciones distintas, una pérdida que no permite bajar el exponente por sí sola.

## Resultado parcial sobre la cota superior

El [manuscrito sobre inicios moderados](output/pdf/moderate.pdf) mejora el exponente de Shin 1 + 0,313093… a 1 + 0,300763… para m ≤ exp(n^(1/4)), con un término o(1) en ambos casos. El enunciado general aparece en el teorema 1. Se usa el teorema de proyecciones de [Katz y Tao](https://arxiv.org/abs/math/0102135) en la formulación racional del apéndice de Chen y Korsky. El argumento es uniforme para las clases con dos factores primos mayores que la longitud L de las filas.

Primero se intentó contar ternas en filas dispersas. Los puntos elegidos en una fibra podían ser muchos menos que los puntos en la fibra completa. Eso invalidaba la cuantificación inicial. La solución fue separar los papeles de los dos primos que intervienen en una incidencia. Solo uno tiene que aportar una progresión larga. El otro puede ser cualquier primo del rango que divida el punto, incluso si su fila no figura en la familia. En la suma de las dos desigualdades se obtiene 10λ ≤ 2 + 2βλ, incompatible con λ > 1/(5−β). La cota del teorema 1 resulta al acercar β por arriba a la raíz mayor de z³−4z+2.

Para el paso de primos a todos los módulos, el teorema 4 del mismo manuscrito da θ ≤ Λ ≤ max(θ,(√13−3)/2) para los exponentes superiores de h_P(n)/n y F(n)/n. Se separan las filas tras el descarte de puntos, que obligan a tener una fibra grande, de los bloques completos necesarios para aplicar el resultado sobre primos. El momento de orden a de la cuenta de divisores pequeños cuesta un error (2K)^a. Elegir a según la escala de K mantiene el error bajo control. [Davis](https://itsdavis.com/solved-conjectures/results/erdos-711-distinct-multiples/transfer/) da además Λ ≤ 2θ.

## Resultado parcial sobre la cota inferior

El [manuscrito sobre intervalos sin representantes](output/pdf/centered.pdf) conserva el término principal de Chen y Korsky y da términos secundarios explícitos. El teorema 1 compara la ganancia con el índice exacto del primorial ajustado, sin ocultarla en un error mayor de la función de contar primos. El teorema 4 combina el árbol de dígitos aleatorio con el mapa de [Hickman y Wright](https://arxiv.org/abs/1801.03176), proposición 4.3. La proposición 5 acota lo que puede conseguir el criterio suficiente para cualquier función residual. La proposición 6 trata el tamaño esperado de la unión sin la estimación por suma cuando Q es comparable con H.

## Reproducción y revisión

Ejecutar «make check» y comparar con [checks.txt](checks.txt). [El README](README.md) explica el argumento binomial exacto usado para el certificado de n = 2^256 y H = 501583n. Se probaron 21760 elecciones de traslaciones y 48028 incidencias de índice negativo. Se enumeraron, entre otros, los 69984 mapas con multiplicidad para Q = 36. Los ensayos de la cota superior incluyen 50 incidencias con primos ajenos a la familia de filas. Las comprobaciones finitas son independientes de las deducciones asintóticas. No hay formalización en Lean.

Dos agentes independientes de Codex (GPT-6) recibieron los manuscritos para buscar contraejemplos sin recibir el dictamen de sus autores. En el lema mixto, si T era disjunto de S, la notación de Vinogradov podía obligar a acotar el valor absoluto de una suma negativa. Se corrigió el factor a−1 a su parte positiva y se añadió una prueba con conjuntos disjuntos. El revisor comprobó el cambio y la nueva sección de transferencia. En la otra nota se precisaron los precios en la comparación de presupuestos, la atribución del mapa de dígitos y el argumento para Q > H. La tabla de doce certificados se recalculó de forma independiente. La remisión del README se corrigió a la sección 4.2. No quedan objeciones internas abiertas. Esta revisión no equivale a arbitraje externo ni certifica prioridad.

## Bloqueo y próximo paso

El enunciado completo continúa abierto. Para un solo primo grande no hay un segundo factor del que obtener pivotes adicionales. En el caso extremo de primos de la misma escala con residuos iniciales arbitrarios, el lema mixto vuelve al umbral L³ del recuento conocido. El promedio modular de la otra nota queda limitado por la función número de divisores, que solo proporciona un factor subpolinómico. Ninguno de estos límites excluye otros argumentos.

El siguiente paso concreto es estudiar las colisiones de las clases t mod p en el lema 2 de la nota superior cuando el conjunto de filas coincide con el de pivotes. Para obtener una mejora uniforme se necesitaría una pérdida de potencia en el recuento simultáneo de (p,t) o una idea que evite ese recuento. La prioridad es decidir si la proximidad a la igualdad para varias pendientes racionales obliga a que las progresiones tengan más puntos distintos que filas.
