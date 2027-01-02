# Guía de trabajo del equipo

Esta guía explica cómo trabajamos en **Tras tus Huellitas**: cómo se organizan las tareas, cómo se usan las ramas y los commits, cómo se abre una Pull Request y qué comandos de Git necesitas en el día a día.

Léela antes de empezar cualquier tarea. Si algo no queda claro, pregunta antes de programar.

## 1. Cómo funciona el proyecto

- **Frontend:** página en `frontend/index.html` (HTML + Tailwind).
- **API:** `main.py` con FastAPI.
- **Base de datos:** PostgreSQL (se integrará más adelante; por ahora no existe).
- **Despliegue:** Vercel. `main` será producción y `develop` la rama de integración.

### Correr el proyecto en local (Linux)

```bash
git clone git@github.com:Vicente28CF/tras-tus-huellitas.git
cd tras-tus-huellitas
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

Cada vez que abras una terminal nueva, entra a la carpeta del proyecto y ejecuta `source .venv/bin/activate`. No hace falta reinstalar dependencias si no cambió `requirements.txt`. (Si usas Windows, los comandos están en el `README.md`.) Si todavía no tienes SSH configurado en GitHub, pide ayuda al líder; también puedes clonar por HTTPS.

Con el servidor corriendo:

- Página principal: http://127.0.0.1:8000
- Documentación interactiva (Swagger UI): http://127.0.0.1:8000/docs

Estado actual: `/` muestra la página principal y `/docs` la documentación de la API. Cada ruta que agregues aparece en `/docs`; ahí la puedes probar con el botón **Try it out**. Si cambias el HTML, recarga el navegador; si cambias Python, `uvicorn --reload` reinicia solo la API. La página carga Tailwind desde internet (Play CDN), así que sin conexión se ve sin estilos.

### Preparar Git por primera vez

Usa el mismo correo de tu cuenta de GitHub (esto se hace una sola vez en tu computadora):

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"
```

Para clonar y subir cambios necesitas que el líder te haya invitado como colaborador y autenticación con GitHub (llave SSH o HTTPS con token). Nunca compartas tus llaves ni tokens con nadie ni los pegues en el código.

## 2. Las dos ramas permanentes

| Rama | Para qué sirve | Quién escribe |
|---|---|---|
| `main` | Versión estable, lista para desplegar a producción. | Nadie directamente: solo recibe merges desde `develop`. |
| `develop` | Integración: aquí se juntan los cambios aprobados del equipo. | Solo mediante Pull Requests revisadas. |

- `main` está protegida en GitHub: no se puede mergear sin PR y 1 aprobación.
- Aunque GitHub todavía no tenga una regla automática en `develop`, la regla del equipo es la misma: **nadie hace commits directos en `main` ni en `develop`**.
- Cada tarea sale de `develop` en su propia rama y regresa a `develop` por Pull Request.
- Cuando hay una versión lista para publicar, el líder pasa `develop` a `main`.

```
issue -> rama (desde develop) -> commits -> push -> PR a develop -> revisión -> merge
develop ------------------------------------------------ (cuando hay entrega) -> PR -> main -> despliegue
```

## 3. Regla de oro: una tarea = un issue = una rama = una PR

1. **Lee el issue completo** (contexto, qué hacer, criterios de aceptación, fuera de alcance). Si algo no es claro, pregunta en el issue antes de programar.
2. **Avisa que lo tomas** comentando en el issue.
3. **Crea una rama desde `develop` actualizado.**
4. **Haz commits pequeños** mientras avanzas.
5. **Sube tu rama y abre una Pull Request hacia `develop`** cuando el issue esté resuelto y probado.
6. **Atiende la revisión.** El líder te hará preguntas y comentarios; responde y sube los ajustes en la misma rama.
7. **Merge y limpieza.** La PR se mergea con al menos 1 aprobación (no mergeas tu propia PR) y se borra la rama. Después actualizas tu `develop` local.

Si una tarea crece demasiado o mezcla cosas distintas, párate y avísalo: se divide en issues más chicos.

## 4. Nombres de ramas

Formato: `tipo/descripcion-corta`

- Minúsculas, guiones en lugar de espacios, sin acentos ni signos.
- Opcional: número del issue al inicio, por ejemplo `feat/12-get-saludo`.
- `tipo` es el mismo de los commits: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`.

| Tipo | Cuándo usarlo | Ejemplo |
|---|---|---|
| `feat` | Funcionalidad nueva (endpoint, página, comportamiento nuevo) | `feat/get-saludo` |
| `fix` | Corrige algo que funciona mal | `fix/validacion-zona` |
| `docs` | Solo documentación | `docs/guia-trabajo` |
| `test` | Solo pruebas | `test/crear-aviso` |
| `refactor` | Reorganiza código sin cambiar lo que hace | `refactor/servicio-avisos` |
| `chore` | Mantenimiento o configuración (dependencias, Docker, herramientas) | `chore/actualiza-dependencias` |

Una rama tiene un solo propósito. No mezcles un `fix` dentro de una rama `feat`.

## 5. Commits

Formato: `<tipo>: <descripción>`

- La descripción puede ser en **español o inglés**, pero mantén el mismo idioma en todo el commit y en la PR. El `tipo` siempre va en inglés.
- En imperativo y con minúscula inicial: "agrega", no "agregado"; "corrige", no "corrigiendo".
- Sin punto final y, en lo posible, 72 caracteres o menos.
- Explica **qué** cambia y **por qué**; el **cómo** ya está en el código.

### Tipos de commit

| Tipo | Cuándo usarlo | Ejemplo |
|---|---|---|
| `feat` | Algo nuevo que antes no existía | `feat: agrega endpoint GET /saludo` |
| `fix` | Corrige un error o comportamiento incorrecto | `fix: rechaza avisos con tipo inválido` |
| `docs` | Solo cambia documentación (README, guías) | `docs: agrega guía de trabajo` |
| `test` | Agrega o corrige pruebas | `test: agrega prueba para crear aviso` |
| `refactor` | Cambia la estructura del código sin cambiar su comportamiento | `refactor: separa validación de avisos` |
| `chore` | Configuración, dependencias, mantenimiento | `chore: fija versiones de dependencias` |
| `style` | Formato o espacios; no cambia lo que hace el código | `style: ordena imports de main.py` |
| `perf` | Mejora el rendimiento | `perf: evita consulta repetida a la base` |
| `ci` | Configuración de integración continua (GitHub Actions) | `ci: ejecuta pytest en cada Pull Request` |
| `build` | Dependencias o forma de construir el proyecto | `build: actualiza FastAPI a 0.171.0` |

Si el commit necesita más explicación, agrega un cuerpo después de una línea en blanco:

```
feat: agrega endpoint GET /saludo

Devuelve un JSON de bienvenida para comprobar el flujo de trabajo
de punta a punta.

Refs #1
```

### Buenos y malos commits

Buenos:

- `feat: agrega endpoint GET /saludo`
- `fix: valida que el tipo de aviso sea permitido`
- `docs: documenta cómo correr el proyecto en Linux`
- `test: agrega prueba para el endpoint GET /saludo`

Malos:

- `cambios`, `arreglos`, `avance`, `ya quedo`, `update` → no dicen qué ni por qué.
- `feat: agrega /saludo y corrige el README y sube dependencias` → mezcla tres cosas distintas.
- `fixed bug` → ¿cuál bug? ¿dónde?

Reglas prácticas:

- Un commit = un cambio lógico. Es mejor varios commits chicos que uno gigante.
- Antes de commitear, revisa `git status` y `git diff` para ver exactamente qué vas a subir.
- Agrega archivos por nombre (`git add main.py`); no uses `git add .` a ciegas.
- **Nunca subas:** `.env`, contraseñas, tokens, claves, `.venv/`, `__pycache__/`, archivos temporales ni datos personales reales de vecinos. El `.gitignore` cubre algunos, pero tú eres responsable de lo que commiteas.
- No mezcles archivos que no tienen relación con el issue.

## 6. Pull Requests

- **Título:** mismo formato del commit: `feat: agrega endpoint GET /saludo`.
- **Base:** `develop`. Tu rama va como *compare*.
- **Una PR por issue**, pequeña y fácil de revisar.
- Escribe la descripción con esta plantilla:

```md
## Qué hace
...

## Issue relacionado
Refs #N

## Cómo se probó
1. ...
2. ...

## Evidencia
- Enlace o captura de /docs, de la página o del Preview de Vercel

## Preguntas del issue
1. ...
```

- Menciona el issue como `Refs #N`. No uses `Closes #N` en PRs hacia `develop`: GitHub solo cierra issues automáticamente cuando el merge va a la rama por defecto (`main`).
- **Evidencia:** cómo comprobaste que funciona. En local con `/docs` o el navegador; cuando Vercel esté conectado, pega el enlace del Preview que aparece en la PR. "En mi máquina funciona" sin pasos no cuenta.
- **Antes de abrir la PR, revisa:**
  - [ ] `git status` está limpio y solo cambiaste los archivos previstos.
  - [ ] Probé localmente el flujo completo y se cumplen los criterios de aceptación del issue.
  - [ ] No hay secretos, datos personales reales ni archivos basura.
  - [ ] La PR apunta a `develop`.
  - [ ] Puedo explicar cada línea que agregué.
- Si en la revisión te piden cambios: haz commits nuevos en la misma rama y `git push`; la PR se actualiza sola. No abras otra PR.
- No hagas `git push --force` después de recibir comentarios.
- Una vez aprobada, el líder mergea con **Squash and merge** (cada PR queda como un commit limpio en `develop`). La rama se borra al mergear con el botón **Delete branch**.

## 7. Comandos de Git del día a día

### Empezar una tarea nueva

```bash
# 1. Ir a develop y actualizarlo
git switch develop
git pull

# 2. Crear tu rama desde develop
git switch -c feat/get-saludo

# 3. Trabajar; revisar qué cambió
git status
git diff

# 4. Guardar cambios
git add main.py
git commit -m "feat: agrega endpoint GET /saludo"

# 5. Subir la rama la primera vez
git push -u origin feat/get-saludo
```

Para subir commits nuevos de esa misma rama ya configurada, basta:

```bash
git push
```

### Si `develop` avanzó mientras trabajabas

```bash
git switch develop
git pull
git switch feat/get-saludo
git merge develop
```

Si hay un conflicto, Git te dirá en qué archivo. No borres código a ciegas: entiende qué cambió de cada lado y, si no sabes, pide ayuda con el conflicto a la vista.

### Después de que tu PR se mergeó

```bash
git switch develop
git pull
git branch -d feat/get-saludo
```

La rama remota se borra con **Delete branch** en la PR o con `git push origin --delete feat/get-saludo`.

### Revisar y deshacer

```bash
git branch                      # ramas locales
git branch -a                   # ramas locales y remotas
git log --oneline --graph -10   # últimos commits
git diff                        # cambios sin preparar
git diff --staged               # cambios ya preparados con git add
git restore archivo.py          # descarta cambios NO guardados en ese archivo (irreversible)
git restore --staged archivo.py # saca el archivo del staging sin borrar los cambios
git commit --amend -m "docs: corrige título del commit"  # solo si aún NO has hecho push
```

### Errores comunes

- **`git push` rechazado** ("fetch first" o "non-fast-forward"): faltan cambios del remoto. Haz `git pull` (o `git merge origin/develop` si estás en tu rama) y vuelve a subir. No uses `--force`.
- **Commitie en la rama equivocada y aún no haces push:** no borres nada; pide ayuda para moverlo a una rama.
- **No quieres subir un archivo:** si es basura recurrente (`.venv`, cachés), va en `.gitignore`; si no, simplemente no lo agregues con `git add`.
- **Rompiste algo:** avisa temprano, muestra el error completo y lo que intentaste. No pasa nada.

## 8. Cómo se trabaja el día a día

- **Issues:** el líder los crea con contexto, criterios de aceptación y fuera de alcance. Pregunta ahí mismo lo que no entiendas antes de codear.
- **Avance diario (Scrum):** comparte un mensaje corto con qué hiciste, qué harás hoy y si tienes algún bloqueo.
- **Bloqueos:** si estás atorado más de 30–45 minutos, pide ayuda con: qué quieres lograr, qué intentaste y qué error sale. Pedir ayuda a tiempo es parte del trabajo.
- **Definición de terminado (DoD):** un issue está terminado cuando cumple sus criterios de aceptación, funciona, fue probado (en `/docs` o navegador y, cuando exista pytest, con pruebas), tiene 1 aprobación y quedó desplegado en el Preview de Vercel (cuando Vercel esté conectado).
- **Uso de IA:** puedes apoyarte en agentes de IA, pero en la revisión tienes que poder explicar cada línea que agregas y por qué está ahí. Si la IA generó algo que no entiendes, pregunta antes de abrir la PR. Si no puedes explicar una línea, no entra.
- **Datos personales:** no uses teléfonos, direcciones ni nombres de vecinos reales en issues, pruebas, commits ni capturas; para ejemplos usa datos inventados. Los avisos reales pedirán consentimiento antes de mostrar el teléfono y nunca mostrarán direcciones exactas.
- **Seguridad:** nunca subas secretos ni claves al repositorio. Las variables de entorno van en `.env` (ignorado por Git) y se documentan sin valores en `.env.example` cuando existan.

## 9. Glosario mínimo

| Término | Qué es |
|---|---|
| **Repositorio (repo)** | El proyecto con todo su historial de cambios. |
| **Clonar** | Descargar el repo a tu computadora con `git clone`. |
| **Rama (branch)** | Línea de trabajo separada para no afectar a otros. |
| **Commit** | Registro de un cambio guardado en tu historial local. |
| **Staging (`git add`)** | Seleccionar qué cambios entran en el siguiente commit. |
| **Push / Pull** | Subir tus commits al remoto / traer los del remoto. |
| **Pull Request (PR)** | Solicitud para revisar y mergear tu rama en otra. |
| **Merge** | Integrar los cambios de una rama en otra. |
| **Squash** | Unir los commits de una PR en uno solo al mergear. |
| **Preview** | Despliegue temporal de una PR en Vercel para probarla antes del merge. |
| **Issue** | Tarea o problema con su contexto y criterios de aceptación. |
