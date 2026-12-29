#!/bin/bash

# Carpeta donde se encuentran los videos
carpeta_videos="videos"  # Cambia esto a la ruta de tu carpeta si es necesario
carpeta_audios="audio"

# Bucle que recorre todos los archivos .mp4 (puedes cambiar la extensión si es necesario)
for archivo_video in "$carpeta_videos"/*.mp4; do
  if [ -f "$archivo_video" ]; then
    # Obtener el nombre del archivo sin la extensión
    nombre_base=$(basename "$archivo_video" .mp4)

    # Crear el nombre del archivo de audio de salida
    archivo_audio="${carpeta_audios}/${nombre_base}.wav"

    # Verificar si el archivo de audio ya existe
    if [ -f "$archivo_audio" ]; then
      echo "El archivo de audio $archivo_audio ya existe. Se salta la extracción."
      continue  # Salta a la siguiente iteración del bucle
    fi

    # Ejecutar ffmpeg para extraer el audio
    ffmpeg -i "$archivo_video" -vn "$archivo_audio"

    # Verificar si ffmpeg tuvo éxito
    if [ $? -eq 0 ]; then
      echo "Audio extraído de $archivo_video a $archivo_audio"
    else
      echo "Error al extraer audio de $archivo_video"
    fi
  fi
done

echo "Proceso completado."