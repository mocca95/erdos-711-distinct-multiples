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

## Punto de partida tras los dos primeros manuscritos

El enunciado completo continúa abierto. Para un solo primo grande no hay un segundo factor del que obtener pivotes adicionales. En el caso extremo de primos de la misma escala con residuos iniciales arbitrarios, el lema mixto vuelve al umbral L³ del recuento conocido. El promedio modular de la otra nota queda limitado por la función número de divisores, que solo proporciona un factor subpolinómico. Ninguno de estos límites excluye otros argumentos.

El siguiente paso concreto es estudiar las colisiones de las clases t mod p en el lema 2 de la nota superior cuando el conjunto de filas coincide con el de pivotes. Para obtener una mejora uniforme se necesitaría una pérdida de potencia en el recuento simultáneo de (p,t) o una idea que evite ese recuento. La prioridad es decidir si la proximidad a la igualdad para varias pendientes racionales obliga a que las progresiones tengan más puntos distintos que filas.

## Continuación del 23 de diciembre

La [primera versión pública](https://github.com/mocca95/erdos-711-distinct-multiples/tree/cf839986d38d558093f2aea35325b552e43b1dc4) comprendía los dos primeros manuscritos. La [recopilación de los cuatro trabajos](output/pdf/erdos-711.pdf) añade las notas sobre la comparación de exponentes y las proyecciones largas.

Se retoma el caso de filas primas con residuos libres. En la escala crítica escribimos L para la longitud y suponemos que tanto la cantidad de primos como el tamaño del conjunto de puntos son de orden L^(3+o(1)) en un intervalo de tamaño L^(4+o(1)). Para las parejas de filas p,q por Y se toman X=Y+h p y Z=Y+k q. En total hay L^(7+o(1)) caminos. Fijada d=X−Z, la pendiente h p recupera p, q y por tanto Y. En cada tiempo entero fijo j distinto de cero la proyección Y+j h p está en la intersección del conjunto con su trasladado en j d. El descarte de diferencias excepcionales combina la proyección de Katz y Tao con la estimación de colisiones modulares sugerida en la [discusión del problema](https://github.com/1337isnot1337/solved-conjectures/issues/1367).

El objetivo intermedio inicial era forzar L^(3+o(1)) pendientes frente a L^(2+o(1)) valores en cada proyección. La razón 3/2 aún queda por debajo de 1,67513. Alargar el conjunto de tiempos hasta H reduciendo los pasos en H pierde H² caminos y solo ahorra H diferencias posibles. Falta aprovechar que las distintas intersecciones proceden todas del mismo conjunto o bien cambiar de método.

### Avance en la transferencia

[Manuscrito 3, comparación de exponentes](output/pdf/fibres.pdf) · [Fuente](fibres.tex).

El parámetro θ mide el exceso sobre 1 del exponente superior de la longitud para primos. Λ denota el exceso correspondiente a todos los módulos. Para θ entre 0 y ρ=(√13−3)/2, el nuevo límite para Λ es el máximo de

- A(θ) = (1+(α−1)θ)/4, con α la raíz mayor de x³−4x+2.
- El supremo sobre enteros a≥1 de a(1+aθ)/(a²+(3+θ)a+4−2θ).

El teorema también da una fórmula continua más sencilla. La comparación mejora estrictamente el mínimo entre 2θ y ρ cuando 1/(9−α)<θ<ρ. Si θ=1/4, la cota anterior era 0,302775… y ahora se obtiene Λ≤0,2921956795. El valor de θ no se conoce. No se amplía aquí la región demostrada de igualdad de los exponentes.

En el caso de un solo primo grande se eligen cofactores de un mismo rango de cardinalidad de fibra. Se aprovecha primero un divisor fijo en la suma de recíprocos de mínimos comunes múltiplos. El orden a+1 del momento conserva la pérdida de redondeo, aunque sea mayor que el término principal. Al combinarlo con el orden a se elimina el tamaño de los cofactores. El asesor que revisó el primer cálculo observó la oportunidad de emplear ambos órdenes. Se revisó de nuevo la demostración tras incorporarlos.

Para dos primos grandes, al elegir el grado mínimo que aparece en una proporción positiva de las incidencias, se pueden podar a la vez ambas familias de proyecciones. Los mínimos pueden venir de puntos distintos. La estimación de solapamiento usa desde el principio las fibras completas con divisor fijo k p y una suma de máximos comunes divisores. Intentar dividir por el cofactor suave k antes de esta estimación perdía una potencia en los puntos descartados.

### Avance en el caso primo

[Manuscrito 4, familias de rectas](output/pdf/paths.pdf) · [Fuente](paths.tex). Antecedentes directos en [Chen y Korsky, apéndice A](https://arxiv.org/abs/2607.26450v2), [Shin](https://github.com/La5u/erdos-711), [Davis, anuncio de la extracción para tiempos fijos](https://github.com/1337isnot1337/solved-conjectures/issues/1367) y su [estimación modular](https://itsdavis.com/solved-conjectures/results/modular-linear-hashing/proof/). La comparación con la extracción de Davis se basa en su anuncio público. No se pudo cotejar íntegramente el archivo SLICE.md.

Una obstrucción en la escala 4/3 obligaría a que una misma colección de filas genere muchas familias a la vez. Si H=L^(δ+o(1)), 0≤δ<1, hay al menos

    L^(−o(1)) max{L⁴/H^(3/2), min(L⁴/H, L⁵/H³)}

diferencias d y por cada una al menos L^(3−o(1))/H rectas. En la familia de d, cada recta x+jhp tiene pareja x+jkq, con hp−kq=d, mcd(h,k)=1 y sin repetir ninguno de los primos usados por la familia. En cada tiempo las primeras coordenadas de las parejas toman como máximo L^(2+o(1)) valores si se admite omitir o(H) tiempos por recta. Hasta δ=2/3 inclusive se tienen todas las proyecciones con cota L^(2+o(1))√H. A δ=2/3 esta última cota no ahorra una potencia frente al tamaño mínimo garantizado para la familia.

El paso crucial fue contar también los pasos dilatados akq con a≤H. El número de divisores controla las representaciones repetidas. La criba grande da un segundo control sobre las diferencias cuando H es corto. En particular hasta δ=1/2 se obtiene el número de diferencias máximo en exponente. Al separar las etiquetas muy repetidas antes del emparejamiento, se pierde solo un factor subpolinómico.

### Barrera comprobada y revisión

El corolario 3 es condicional. Un enunciado anterior imponía una desigualdad de proyecciones sobre todas las rectas. El árbitro señaló que en ese caso ya bastaba dividir el intervalo en bloques cortos, como en el apéndice A de Chen y Korsky. El nuevo enunciado solo exige el control fuera de un conjunto reducido de diferencias que puede depender de las filas. No presupone una unión pequeña de las filas.

La proposición 4 da una barrera matemática precisa. Incluso si se admiten hasta L^(4−η) diferencias excepcionales, fijarlas antes de las filas en el caso de tiempos fijos equivale a la desigualdad general de proyecciones enteras. La prueba toma potencias cartesianas, comprime con un funcional lineal aleatorio sobre un cuerpo primo y traslada las pendientes a dos productos de primos. El paso final funciona incluso con h y k de orden L/H. Para H=3 las rectas 0, j−1 y 3−j excluyen todo exponente inferior a 3/2 en esa versión. La proposición no demuestra que la variante dependiente de las filas sea más fácil.

Otras vías que no se cerraron fueron intentar hacer inyectiva la proyección en el centro y obtener la energía aditiva óptima de sus vecinos. La estimación de colisiones para las otras proyecciones no da ese control. Tampoco basta prolongar los caminos. Incluso con todas las proyecciones de tamaño L², la razón de exponentes garantizada cae de 3/2 a (3−δ)/2. El exponente 1,675130… de Katz y Tao empleado en los lemas no alcanza ese umbral.

Tres agentes distintos de los autores de las pruebas revisaron adversarialmente la comparación de exponentes, los caminos y la proposición de codificación. Las versiones corregidas pasaron las revisiones internas sin objeciones matemáticas pendientes. No hubo revisión humana ni verificación formal. [Ensayos](continuation_checks.py) y [salida esperada](checks.txt) se reproducen con «make check». Incluyen 150 evaluaciones racionales de las identidades, 16 momentos de intervalos trasladados, los 361 funcionales sobre el plano de 19 elementos por coordenada y seis enumeraciones de caminos. La terna codificada comprueba los seis primos y las proyecciones, sin alcanzar la cota asintótica de cardinalidad del corolario.

### Estado y siguiente paso

El enunciado sigue abierto. La cota incondicional del exponente sigue siendo 4/3. Para avanzar por esta vía hay que explotar el uso simultáneo de los mismos inicios b_p en muchas diferencias d. Como siguiente objetivo, para cada fila fija p estudiar el número de pares d,d′ con dos rectas seleccionadas que usan p y tienen centros distintos. Las diferencias de centros han de ser múltiplos pequeños de p. Una estimación que descarte familias de tamaño L^(3−o(1)) para todas salvo L^(4−c) diferencias, con c fijo positivo, en alguna cuadrícula fija y con proyecciones de tamaño L^(2+o(1)), rompería la barrera 4/3. La codificación del caso aislado varía las filas con d, y por eso no resuelve ese problema simultáneo.

**Primer intento de comparar diferencias.** Para H fijo se usan al menos L^(7−o(1)) rectas contando sus repeticiones entre familias. Hay como máximo sL²=L^(5+o(1)) opciones de (p,x,h) para la primera recta. Por Cauchy hay al menos L^(9−o(1)) pares ordenados de apariciones de una misma recta, y los pares diagonales son despreciables. Hay hasta L^(8+o(1)) pares de diferencias. La escala media garantizada es por tanto solo L^(1−o(1)) rectas comunes. En un tiempo fijo j, la suma sobre todas las parejas d,d′ de los tamaños de V∩(V+jd)∩(V+jd′) es a lo sumo |V|³≤L^(9+o(1)), pues la terna de puntos recupera las dos diferencias. Las dos cuentas tienen el mismo exponente. Esta prueba directa por coincidencia de la recta completa no fuerza una contradicción. El siguiente caso a estudiar es la coincidencia del primo sin exigir igualdad de centros ni de multiplicadores.
