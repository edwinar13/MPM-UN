# Pendientes del proyecto

Lista única de lo que queda por hacer o decidir. Cada ítem dice de dónde salió y
enlaza el documento con el detalle; los planes conservan su historia, pero **lo
pendiente se lleva aquí**. Al cerrar un ítem: marcarlo `[x]` con la fecha y el
commit, y dejarlo hasta la siguiente limpieza.

Última revisión: 8 de octubre de 2026. Próxima entrega: revisión de avance de la
aplicación (≈ 15 de octubre de 2026).

## 1. Interfaz (revisión vista por vista, en curso)

- [x] Íconos como recursos de Qt (`iconos.qrc`) — 7 oct.
- [x] Resultados: animación, gráficas (claves corregidas, desplazamientos) y tabla
      (columnas únicas, csv) — 7–8 oct.
- [x] Dibujo: datos, mallado, materiales, puntos materiales y contornos; gravedad al
      diálogo de etapas; flecha de fuerza corregida — 8 oct.
- [x] Menú de ejecutar: selección y fps guardados en el proyecto
      (`CONFIGANALISIS.PUNTOSMATERIAL_ANALISIS`, `CONTORNOS_ANALISIS`, `FPS`),
      resumen de etapas en el panel, fps al diálogo de etapas, verificación de
      puntos dentro de la malla corregida — 8 oct. Consolidación 1D desde el botón
      Ejecutar igual bit a bit a la corrida del 7 oct.
- [x] Proyectos leídos y escritos en UTF-8 (antes cp1252: un archivo UTF-8 hecho
      fuera de la aplicación quedaba con tildes dañadas al guardarlo) — 8 oct.
- [x] Ventana principal y configuración: menú Vista conectado (F5–F9), menús sin
      función retirados (importar/exportar, copiar/pegar/cortar, regla, dibujo,
      ayuda), tabla de atajos corregida, caja de búsqueda retirada — 8 oct.
- [x] Ejemplos de la página de inicio: las cuatro tarjetas abren los proyectos
      validados de `test/7` (viga, capacidad portante, talud, consolidación 1D),
      guardados en `app/resources/ejemplos` sin resultados. Al hacer clic se pide
      dónde guardar la copia y se abre lista para correr; el original no se toca.
      Se retiraron los `.mpm` de 2022 y la tarjeta del disco — 9 oct. La cuarta
      tarjeta pasa de la consolidación 1D a la 2D (caso 7.3 de Caro) — 22 oct.
- [ ] Imágenes de las tarjetas de ejemplo (las cambia el autor).
- [ ] Reporte PDF: el botón está oculto. Rehacerlo con etapas, gráficas reales y
      claves actuales (`controller_MenuResultTable.signalGeneratePdf`).
- [x] "Campo de vectores" de la animación de resultados: revisado, apunta bien
      (la flecha se dibuja en coordenadas de escena y la vista invierte el eje y;
      la del dibujo fallaba porque ignora la transformación) — 8 oct.
- [x] Rutas `app/resources/...` del código: íconos a `:/iconos/...`; fuentes y
      `db_mpmun.json`/`Config.json` desde `config.RESOURCES_DIR`. La aplicación ya
      no depende del directorio desde el que se ejecute — 8 oct.
- [x] Etapa cuasi-estática que se detiene sin converger (tope de iteraciones o de
      tiempo) o sin convergencia evaluable: diálogo de avisos al terminar — 8 oct.
- [x] Reglas de estilo con `#nombre` de widgets que ya no existen: 121 selectores
      retirados de 12 `.ui`, vistas idénticas píxel a píxel antes y después — 8 oct.
- [x] Tamaño de malla con 4 decimales (antes 2: no se podía armar 7×7 partículas
      por elemento de 0.1 m); tooltip con los datos del punto material bajo el
      puntero y, al seleccionar puntos, suma y valores de sus fuerzas — 8 oct.
- [x] Animación de resultados: selector de etapa (reproduce todas o una, con el
      tiempo propio de la etapa: incremento o segundos) y campo "Ir al frame".
      Los resultados guardan el material de cada grupo por etapa y el color por
      material cambia al entrar a la etapa que lo cambia (falla del talud) — 9 oct.
- [x] Resultados: flechas de las fuerzas (rojo) y velocidades iniciales (azul)
      asignadas a los puntos, como en el dibujo; siguen al punto en la animación
      y se ocultan con "Ver cargas y velocidades" — 10 oct.
- [ ] Tabla resumen: se congela con muchos puntos. Filtra en cada tecla
      (`textEdited`) y llena un `QTableWidget` con una celda por valor: el talud
      completo son 6740 × 172 = 1 159 280 filas × 21 columnas (≈ 24 M celdas).
      Opciones: filtrar al pulsar Enter, tope de puntos con aviso (el CSV sigue
      exportando todo), o `QTableView` con modelo propio. Además la columna
      "Tiempo" del CSV mezcla incrementos (0–10) y segundos acumulados (10–18):
      agregar columnas de etapa y tiempo propio de la etapa — 12 nov.

## 2. Cargas

- [ ] **Cargas por etapa**: la velocidad inicial se queda en las partículas; cada
      etapa activa sus propios juegos de fuerzas. Lo pide el muro (relleno y
      sobrecarga en etapas distintas)
      ([plan_simplificacion_cargas.md §8](plan_simplificacion_cargas.md)).
- [ ] **Carga distribuida sobre una línea**: dar q [kPa] y un tramo, y que la app
      reparta F = q·L/n entre las partículas de ese borde. Hoy se escribe la fuerza
      de cada partícula a mano (p. ej. −0.142857142857143 en la consolidación 1D),
      con riesgo de decimales mal copiados o de dejar alguna sin carga. El borde
      se debe buscar con tolerancia (ver `traction_forces` en `motorMPM/mesh.py`,
      corregido el 8 oct.: la igualdad exacta dejaba una partícula por fuera).

## 3. Doble fase (consolidación)

- [ ] **Base drenante**: casilla "Drenante" en cada restricción (clave `DRENANTE`,
      apagada por defecto = comportamiento actual). El motor recibe una lista de
      nodos para el esqueleto y otra para el agua; variante nueva de las funciones
      de contorno de `dos_fases.py` sin tocar las originales. Validación: la
      consolidación 1D sigue idéntica bit a bit y, con la base drenante, reproduce
      Terzaghi con doble drenaje (camino H/2). Estimado: 1 día. Al hacerlo, poner
      en los contornos el tooltip sobre drenaje/impermeabilidad.
- [ ] Borde impermeable que se mueve (p. ej. placa de carga): en la formulación v-w
      exige w·n = v·n, no w = 0. Necesita una condición nueva en el motor y su
      validación. Trabajo futuro.
- [ ] **dt de consolidación con el límite del arrastre** (postergado, 22 oct.: si
      no hay tiempo, queda como limitación en la tesis): hoy el dt sale solo de la
      onda no drenada (CFL). El arrastre de Darcy, explícito, exige además
      dt < 2k / (n·g·(1 + n·ρw/ρd)). En la consolidación 2D de Caro (malla 0.5,
      Courant 0.5) el CFL dio 6e-4 s y el límite del arrastre es 5.9e-4 s: la
      corrida explotó en el paso 386 (partícula fuera de la malla). Mientras
      tanto, bajar el Courant (0.2 en los ejemplos). Arreglo: tomar el menor de
      los dos en `compute_two_phase_dt`, que el ejecutor use esa misma función y
      avisarlo en el diálogo; el 1D (dt 2e-4) no cambia. **Para la tesis:** el
      límite es proporcional a k; con la permeabilidad de Caro (1e-3 m/s, de
      arena) no molesta, pero con una arcilla (~1e-8 m/s) daría dt ~1e-8 s,
      inviable con el esquema explícito. Tratar el arrastre de forma implícita
      sería trabajo futuro — 10 y 22 oct.
- [ ] Restricciones actuales de la etapa de consolidación: un solo material y sin
      multicuerpo ([plan_dos_fases_ui.md](plan_dos_fases_ui.md), decisión 3).
- [ ] **Nivel freático en una fase (esfuerzos efectivos), para el muro** — pedido
      del director, 18 nov. No usa la doble fase: el motor de Caro no tiene nivel
      freático, presión hidrostática ni succión, y sus casos validados son con
      gravedad 0 (solo exceso de presión de poros). Para agua en reposo basta:
      - u = γw·(z_NF − y) por partícula bajo el nivel freático (0 encima),
        recalculada cada paso con la posición actual;
      - a `particles_to_nodes` / `particles_to_nodes_gauss2` se les pasa
        `sig − u` en (xx, yy, zz) (compresión negativa); `sig` sigue siendo
        efectivo para Mohr-Coulomb y la actualización de esfuerzos. Se hace en
        `model_execute_analysis.py` (líneas ~461 y ~601), sin tocar `explicit2.py`;
      - densidad saturada para el material bajo el nivel freático;
      - el contacto transmite solo el empuje del agua del relleno y la subpresión;
        el agua libre (sin suelo) sigue entrando como carga;
      - interfaz: cota del NF y γw, campo de resultados `PRESIONPOROS`;
      - verificación: columna de suelo con NF (σ'v = γ·z arriba, γ'·z abajo).
      Alternativa sin código: densidad sumergida + empuje del agua como fuerzas.
      Esfuerzo ≈ 2 días.

## 4. Validación y decisiones de modelo

- [x] **Reiniciar posiciones por etapa** (`REINICIARPOSICIONES`; en el diálogo,
      "Reiniciar: Deformaciones y posiciones"). Revierte la decisión del 24 sep.
      (`plan_fase_b.md` §6.3): el modelo dibujado es el terreno actual y el
      asentamiento del geostático (0.40 m en el talud) es numérico, así que la
      falla parte de las posiciones dibujadas con los esfuerzos del geostático,
      como `talud_2021.py`. Prueba de 0.3 s contra el script desde el mismo
      geostático: posiciones a 6e-9 m, esfuerzos a 7e-4 kPa (no es bit a bit
      porque el proyecto actual numera los puntos en otro orden) — 21 nov.
- [ ] Talud con la discretización publicada por Sandoval (0.25 m, base 0.25 m,
      rampa de 50 pasos, 25 960 puntos): `talud_2021_025.py` en la carpeta de la
      referencia y el mismo modelo en la app, para comparar con d = 6.51 m
      (G8, suelo 14), medida del pie del talud al pie del depósito — 21 nov.

- [x] Tolerancia de la capacidad portante: `tolff = 0.011`, la misma de
      `Ca_portante2.py` (con 0.01 los esfuerzos cambian ~15 %;
      [plan_pre_validacion.md §5.5](plan_pre_validacion.md)) — 9 oct.
- [x] Talud: fase de falla de dos cuerpos reanudando desde el checkpoint del
      geostático — idéntica bit a bit a la referencia desde el mismo geostático
      ([plan_fase_b.md §6.4](plan_fase_b.md)), 25 sep.
- [x] Talud armado desde la interfaz con las mismas 6740 partículas del script:
      la malla Estructurada dejaba por fuera los 40 centros que caen justo sobre
      la línea del talud (ahora un punto sobre el borde cuenta como dentro, como
      en el script) — 9 oct.
- [x] Corridas definitivas en `test/7`: viga, capacidad portante, talud de dos
      etapas y consolidación armados y corridos desde la interfaz y comparados
      con sus referencias
      ([validaciones_definitivas.md](Importantes_para_tesis/validaciones_definitivas.md))
      — 9 oct.
- [x] Consolidación 2D (caso 7.3 de Caro González, 2024) armada y corrida desde la
      interfaz; mapas de σyy y p con los mismos patrones de las Figuras 7-28 y
      7-29 (α = 0.05, Courant 0.2) — 22 oct.
- [ ] Comparar la consolidación 2D con los números del script de Wilson Caro
      (serie de p en P(0, H/2), α y dt que usó) cuando lo entregue.
- [ ] Partículas de frontera: decidir y justificar qué función se adopta en la punta
      de la cuña ([deteccion_particulas_frontera.md §8](deteccion_particulas_frontera.md)).
- [ ] Extras si queda tiempo: `Disc.py` (contacto con solución analítica) y
      `Collapse_contact.py` ([plan_fase_b.md](plan_fase_b.md)).

## 5. Contacto

- [ ] Normales en superficies inclinadas: el gradiente de masa da errores de
      15–40° y frena el deslizamiento; hoy se usa la normal vertical. Trabajo
      futuro: normales desde la geometría
      ([contacto_multicuerpo.md](contacto_multicuerpo.md)).
- [ ] **El contacto 'fija_y' depende del orden de los grupos**: da normal +y al
      PRIMER grupo seleccionado (lo supone abajo) y −y al segundo. En el talud la
      base va primero y funciona; en el primer muro (22 oct.) el muro quedó
      primero, el contacto de la base se leyó al revés y el muro cayó en caída
      libre a través de la fundación (1.6 m en 0.6 s) hasta sacar partículas de
      la malla. La interfaz no lo advierte. Se resuelve con las normales 'ejes'
      (no dependen del orden; desde el 28 oct. son el valor por defecto de las
      etapas nuevas); con 'fija_y' el tooltip avisa que el primer grupo debe ser
      el de abajo.
- [x] **Normales de contacto 'ejes'** (muro): la normal por gradiente redondeada a
      ±x o ±y, nuevo modo de `contact2` y campo "Normales de contacto" en el
      diálogo de etapas. 'fija_y' idéntico bit a bit (muro de dos cuerpos, 19
      campos, diferencia 0); bloques contra la solución analítica exactos en
      pared vertical, piso y esquina — 28 oct.
- [ ] **Amortiguamiento después del contacto** (`AMORTIGUAMIENTOCONTACTO =
      'despues'`, `_run_one_mpm_step_multibody_damp_post`; 'antes' = original,
      por defecto). Con él el muro queda en equilibrio real (ΣF ≈ 0) y desliza
      cuando debe; el μ crítico del muro pequeño queda entre 0,15 y 0,20
      (`MODELO MURO/docs/04_amortiguamiento_despues_del_contacto.md`). Falta:
      campo en el diálogo de etapas y las pruebas de bloque — 27 nov.
- [ ] Caso del muro en voladizo (objetivo de la tesis), trabajado fuera de este
      repositorio: requiere normales horizontales en el contacto muro–relleno y
      revisar el amortiguamiento local en el paso multicuerpo antes de traerlo.
- [x] **Cuerpos con varios materiales** — hecho 2 dic. Campo "Cuerpo" en la
      tarjeta del grupo (clave `CUERPO` en `PUNTOSMATERIAL`; vacío = el grupo es su
      propio cuerpo). Los grupos con el mismo cuerpo comparten el campo de
      velocidades y cada uno conserva su material; el contacto exige 2 cuerpos,
      no 2 grupos. Verificado con el muro M1 corto (geostático + 0,3 s): el
      código nuevo da bit a bit lo mismo que el anterior, y el suelo partido en
      Fundación + Relleno (mismo material, mismo cuerpo) también, partido en
      orden o por geometría. Con la fundación 10 veces más rígida su
      asentamiento geostático baja de 4,8 a 0,5 mm.
- [ ] **μ distinto por cara de contacto** (base vs. respaldo del muro): hoy un
      solo μ por etapa vale para todo el contacto. En el volteo con μ = 0,6 la
      fricción en el respaldo "cuelga" el relleno del vástago y estabiliza el
      muro. Con las normales 'ejes' se podría usar μ_base en caras ±y y
      μ_respaldo en caras ±x — 2 dic.
- [ ] Fuerzas de contacto por nodo como resultado (empuje sobre el vástago,
      presión bajo la zapata → momento y resortes equivalentes) — 30 nov.
      Lo pidió el director el 12 dic.: comparar los empujes del MPM con la
      distribución clásica. Mientras tanto se sacan de SIGXX de las partículas
      del relleno pegadas al vástago (ya se guardan); sale ruidoso, hay que
      promediar por celda y en el tiempo.
- [ ] **Penetración de partículas en el muro con giro grande** (M5d, 13,6°):
      atribuida a las normales 'ejes' (solo ±x o ±y). El director sugiere
      descartar el paso de tiempo, como en DEM: correr M5d con Courant 0,05 y
      comparar la penetración. Si persiste, queda como limitación; el arreglo
      es la normal desde la geometría del cuerpo — 12 dic.

### Resultados y etapas (vistos con el muro, 30 nov.–1 dic.)

- [ ] **Reanudar conserva los resultados previos**: hoy una corrida reanudada
      guarda solo las etapas que corrió y reemplaza las anteriores. Conservar las
      etapas 1..N−1 si el proyecto aún las tiene.
- [ ] **Desplazamientos continuos entre etapas dinámicas seguidas**: hoy se
      reinician en cada etapa; reiniciar solo al salir de una cuasi-estática.
- [ ] **Eje de tiempo de las gráficas**: el geostático ocupa una unidad por
      incremento y la dinámica va en segundos en el mismo eje (10 incrementos +
      6 s = "16"). Marcar el inicio de cada etapa o graficar una etapa sola.
- [ ] **Confirmar antes de reemplazar resultados por parciales**: una corrida
      cancelada (también al cerrar la ventana de progreso) guarda sus parciales
      encima de los resultados completos; pasó con el muro v3 el 1 dic.
- [ ] **Flechas de carga en lugar equivocado tras editar grupos**: con el muro
      de fundación rígida (2 dic.), después de crear grupos nuevos y poner las
      cargas, el dibujo y los resultados mostraban flechas en otras partículas;
      al cerrar y reabrir el proyecto quedaron bien. El cálculo usó las cargas
      correctas (el asentamiento está bajo la carga). Es solo de dibujo.

## 6. Rendimiento

- [ ] Índice inverso nodo → índice activo y partículas por elemento (CSR): sin
      cambio en los resultados, 10–40x estimado. Luego escalado de masa
      ([rendimiento_y_costo_computacional.md §6](rendimiento_y_costo_computacional.md)).
- [x] Animación de resultados en modelos grandes, arreglos rápidos: no se mueven
      ni recolorean flechas y etiquetas ocultas, las visibilidades ya no se
      cambian al pintar y la escena de resultados no usa índice espacial. Talud
      de 6740 partículas: de ~1.1 s a ~0.4 s por frame, imagen idéntica píxel a
      píxel — 9 oct.
- [ ] **Animación con una sola capa de partículas** (postergado, 9 oct.: no se
      hace por ahora): un ítem que dibuja todas las
      partículas de una vez, con los colores del frame calculados con numpy, en
      lugar de 4 ítems de Qt por partícula (punto, círculo, flecha, texto).
      Estimado: decenas de ms por frame en el talud (hoy ~0.4 s). Hay que
      rehacer encima etiquetas, flechas, panel de detalle y la selección de
      puntos para gráficas. ~1 día.
- [ ] **Tamaño de los proyectos con resultados** (postergado, 9 oct.: no se hace
      por ahora): el talud definitivo pesa 430 MB y tarda ~75 s en abrir
      (`json` con todos los frames de las 6740 partículas, 18 campos, como
      listas de texto). Medido el 9 oct.: ~26 s leer el `json` y ~41 s armar la
      escena de resultados; igual antes y después de los cambios de la
      animación. Opciones: guardar los resultados aparte en binario (`.npz`
      junto al `.json`), o en float32 y sin campos derivables (DESPL*,
      magnitudes XY); revisar también por qué tarda tanto armar la escena.
      Decidir antes de que crezcan los casos del muro.
