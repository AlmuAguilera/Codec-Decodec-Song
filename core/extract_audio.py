import librosa
import soundfile as sf
import os


def extraer_audio(ruta_video, ruta_audio_salida):
    # Carga el audio del video (detecta automáticamente el stream de audio)
    audio, sr = librosa.load(ruta_video, sr=None)
    # Guarda el audio extraído en formato WAV
    sf.write(ruta_audio_salida, audio, sr)

path_videos = './videos'
path_audios = './audio'
for video in os.listdir(path_videos): 
    ruta_video = f'{path_videos}/{video}'
    name, _ = video.split('.')
    auido_name = f'{name}.wav'

    if auido_name not in os.listdir(path_audios):
        extraer_audio(ruta_video, f"{path_audios}/{auido_name}")