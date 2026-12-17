# Reyes Prime v2

## Cómo obtener el .exe y la .apk (sin instalar nada en tu PC)
1. Crea una cuenta gratis en github.com y un repositorio llamado `reyes-prime`.
2. Sube todo el contenido de esta carpeta (incluida `.github`).
3. En la pestaña Releases/Tags crea la etiqueta `v2.0.0`, o desde la terminal: `git tag v2.0.0 && git push --tags`.
4. GitHub compila solo (pestaña Actions, unos 10 minutos) y publica `ReyesPrime-Setup.exe` y `ReyesPrime.apk` en Releases.
5. Abre `download/index.html`, cambia `TU_USUARIO` por tu usuario de GitHub y publica esa página (por ejemplo con GitHub Pages). Su botón descarga las dos versiones a la vez.

## Probar sin compilar
Abre `www/index.html` en el navegador (o con `?tv=1` para ver el modo TV). Pulsa ⚙ y pega tu clave gratuita de TMDB (themoviedb.org/settings/api); para reproducir, añade tu servidor Jellyfin y su clave API.

## Instalar en la tele
Activa la depuración USB/ADB y ejecuta `adb connect IP_DE_LA_TELE` y `adb install ReyesPrime.apk`; o copia la APK a un USB y ábrela con un explorador de archivos.

## Bloqueador de anuncios
- Windows: bloquea en la red los dominios y rutas de anuncios y las ventanas emergentes.
- Android: el mismo bloqueo dentro del WebView de la app, más ventanas emergentes bloqueadas.
- Alcance: protege el tráiler y el resto de la app. No puede bloquear anuncios incrustados dentro del propio vídeo de YouTube.
