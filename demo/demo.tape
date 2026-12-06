Output demo.mp4

Set Shell "bash"
Set FontSize 15
Set Width 1320
Set Height 800
Set Padding 24
Set Theme "Catppuccin Mocha"
Set TypingSpeed 120ms
Set Framerate 30
Set WindowBar "Colorful"
Set BorderRadius 8
Set Margin 14
Set MarginFill "#1e1e2e"
Set PlaybackSpeed 1.0

# Base de datos de demostración: copia de la real, sin tocar la original
Env HOME "/tmp/bether-demo"
Env BROWSER "true"
Env PATH "/home/esteban/dist/bt:/home/esteban/.local/bin:/usr/local/bin:/usr/bin:/bin"

Hide
Type "rm -rf /tmp/bether-demo && mkdir -p /tmp/bether-demo/.bether && cp /home/esteban/.bether/bookmarks.db /tmp/bether-demo/.bether/ && clear"
Enter
Show

# --- Versión y ayuda ---
Type "bt v"
Sleep 600ms
Enter
Sleep 3s

Type "bt -h"
Sleep 600ms
Enter
Sleep 5s

# --- Listado y filtros ---
Type "bt bm"
Sleep 600ms
Enter
Sleep 5s

Type "bt bm -w Estudio"
Sleep 600ms
Enter
Sleep 4s

Type "bt bm -t python"
Sleep 600ms
Enter
Sleep 4s

Type "bt bm -n python"
Sleep 600ms
Enter
Sleep 4s

Type "bt bm -u github"
Sleep 600ms
Enter
Sleep 4s

Type "bt bm -d 2026-12-05"
Sleep 600ms
Enter
Sleep 4s

Type "bt bm -w Datos -t python"
Sleep 600ms
Enter
Sleep 3.5s

# --- Agregar marcadores ---
Type `bt bm ad https://fastapi.tiangolo.com/ -w Trabajo -t python,api -n "FastAPI Docs"`
Sleep 600ms
Enter
Sleep 4s

Type "bt bm ad https://example.com"
Sleep 600ms
Enter
Sleep 3.5s

Type "bt bm -w All"
Sleep 600ms
Enter
Sleep 4s

Type "bt bm -w Trabajo"
Sleep 600ms
Enter
Sleep 4s

# --- Abrir en el navegador ---
Type "bt bm op 18"
Sleep 600ms
Enter
Sleep 3s

# --- Workspaces ---
Type "bt ws"
Sleep 600ms
Enter
Sleep 4s

Type "bt ws op 3"
Sleep 600ms
Enter
Sleep 3s

# --- Errores controlados ---
Type "bt bm ad no-es-url"
Sleep 600ms
Enter
Sleep 3s

Type "bt bm op 999"
Sleep 600ms
Enter
Sleep 3s

Type "bt ws op 99"
Sleep 600ms
Enter
Sleep 3s

Type "bt ws rm 2"
Sleep 600ms
Enter
Sleep 3s

# --- Limpieza de la demo ---
Type "bt ws rm 1"
Sleep 600ms
Enter
Sleep 3s

Type "bt ws"
Sleep 600ms
Enter
Sleep 4s

Type "bt bm rm 24"
Sleep 600ms
Enter
Sleep 2.5s

Type "bt bm rm 25"
Sleep 600ms
Enter
Sleep 2.5s

Type "bt bm"
Sleep 600ms
Enter
Sleep 5s
