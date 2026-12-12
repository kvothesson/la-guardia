# La Guardia

Terror de buscar la anomalía. Sos el sereno de un museo de ciencias naturales de pueblo, turno de 00 a 06. En cada ronda entrás a oscuras con la linterna: si la sala está igual, seguís; si algo cambió, lo anotás. Un error y la noche empieza de nuevo.

Se juega en https://kvothesson.com/la-guardia/

- Tres salas (exhibición, depósito y taller de taxidermia), treinta anomalías y dos finales.
- Las imágenes de las salas están generadas con Gemini: una base por sala y una versión por anomalía, idéntica salvo un cambio.
- Todo lo demás es código en un solo `index.html`: linterna, tubo que parpadea, grano, anomalías que se mueven y sonido sintetizado.

## Probar en la PC

`abrir.cmd`, o `python -m http.server 5521` y abrir http://127.0.0.1:5521/

## Herramientas

- `herramientas/recibir.py`: guarda en `assets/` las imágenes que salen de la pestaña de Gemini.
- `herramientas/medir.py <sala>`: mide dónde cambia cada anomalía respecto de la base.
