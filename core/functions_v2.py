import numpy as np 
from scipy.fft import fft 
from scipy.io import wavfile
import matplotlib.pyplot as plt
import subprocess
import os 
from pydub import AudioSegment
import pandas as pd
from core.utils import resource_path
import soundfile as sf
from pathlib import Path


# VARIABLES GLOBALES 
NBITS = 16
OCTAVA = 2

def extract_audio(audio_path, sample_rate=44100):
    #audio_path = resource_path(audio_path)
    audio_path = Path(audio_path)

    # Si es ruta relativa, hacemos que apunte a la carpeta correcta
    if not audio_path.is_absolute():
        # subimos un nivel desde core/ a codec_song/
        base_dir = Path(__file__).resolve().parent.parent
        audio_path = base_dir / "audio" / audio_path.name

    # Verificamos existencia
    if not audio_path.exists():
        raise FileNotFoundError(f"No se encontró el audio: {audio_path}")

    #cargar video y extraer el stream del aduio 
    audio_data, fs = sf.read(audio_path)
    return audio_data, fs

def audio_2_frec_en_tiempo(audio_data, fs): 
    # convertir mano 
    if len(audio_data.shape) == 2:
        audio_data = audio_data.mean(axis=1)
    
    audio_len = len(audio_data)
    
    # pasar a frecuencia FFT 
    fft_audio = fft(audio_data)
    P2 = np.abs(fft_audio/audio_len)
    P1 = P2[:audio_len//2 + 1]
    P1[1:-1] = 2*P1[1:-1]
    
    # vector frecuencias 
    vector_frecuencia = fs*np.arange(0, audio_len//2 + 1)/audio_len
    
    # Filtrado por umbral
    umbral = np.max(P1) * 0.05
    frecuencias_presentes = vector_frecuencia[P1 > umbral]

    # Paso 5: Frecuencia vs tiempo
    ventana_t = 0.1
    Nvent = int(round(ventana_t * fs))
    num_ventanas = audio_len // Nvent

    frecuencia_media_t = np.zeros(num_ventanas)
    tiempo = np.arange(num_ventanas) * ventana_t

    for i in range(num_ventanas):
        seg = audio_data[i*Nvent:(i+1)*Nvent]
        Y = np.abs(fft(seg))
        P1seg = Y[:len(Y)//2 + 1]
        idx = np.argmax(P1seg)
        frecuencia_media_t[i] = fs * idx / len(Y)

    return frecuencia_media_t, tiempo, ventana_t

def codec_message_in_song(frecuencia_media_t, t_ini, message, ventana_t):
    idx_ini = round(t_ini / ventana_t)
    # print('Indice original: ', idx_ini)

    ascii_vals = np.array([ord(c) for c in message])
    num_letters = len(ascii_vals)
    idx_final = idx_ini + num_letters * NBITS
    
    frecuencia_codec = frecuencia_media_t.copy()
    factor = 2 ** OCTAVA
    segment_frec = frecuencia_codec[idx_ini:idx_final].copy()
    
    # CODIFICAMOS EL MENSAJE
    bits_matrix = np.array([list(format(v, f'0{NBITS}b')) for v in ascii_vals], dtype=int)
    binario_vector = bits_matrix.flatten()
    # print(binario_vector)
    
    for j in range(len(binario_vector)):
        if binario_vector[j] == 1: 
            segment_frec[j] = segment_frec[j] * factor
        else: 
            segment_frec[j] = segment_frec[j]/factor
    
    frecuencia_codec[idx_ini:idx_final] = segment_frec
    return frecuencia_codec

def decodec_message_in_song(frec_original, frec_modificada): 
    
    if len(frec_original) != len(frec_modificada): 
        print("ERROR: NOT THE SAME SONG")
        return -1
    
    vect_mod=[]
    indx=[]
    for i in range(len(frec_original)): 
        if frec_original[i] != frec_modificada[i]: 
            vect_mod.append(frec_modificada[i])
            indx.append(i)
    
    binario_codec = []
    for j in range(len(vect_mod)): 
        if vect_mod[j] > frec_original[indx[0]+j]: 
            binario_codec.append(1)
        else: 
            binario_codec.append(0)
            
    L = len(binario_codec)
    num_chars = L // NBITS
    binario_codec = binario_codec[:num_chars * NBITS]
    binario_codec = np.array(binario_codec)
    
    matriz_bin = binario_codec.reshape(num_chars, NBITS)
    valores = np.array([int("".join(map(str, fila)), 2) for fila in matriz_bin])
    message = ''.join(chr(v) for v in valores)
    
    return binario_codec, valores, message

def save_frecuencia(frec_original, frec_mod, tiempo, titulo):
    plt.figure(figsize=(10, 4))
    plt.plot(tiempo, frec_original, linewidth=2)
    plt.plot(tiempo, frec_mod, ':', linewidth=1.5)
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Frecuencia (Hz)")
    plt.title(titulo)
    plt.legend(["Version Original", "Version Marta"])
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"images/{titulo}.png", dpi=300)
    plt.close()
    
    return f"images/{titulo}.png"
    

def leer_and_codec_info(flag, filecsv=resource_path('data/canciones_mensajes_timepo.csv')):
    df = pd.read_csv(filecsv, skipinitialspace=True)
    data = df[df['song'] == flag]
    
    song = str(data['song'].iloc[0])
    word = str(data['word'].iloc[0])
    time = int(data['tIni'].iloc[0])
    audioPath = str(data['audioPath'].iloc[0])
    audioPath = resource_path(audioPath)
 
    audio_data, fs = extract_audio(audioPath, sample_rate=44100)
    frecuencia_media_t, tiempo, ventana_t = audio_2_frec_en_tiempo(audio_data, fs)
    
    frecuencia_modificada = codec_message_in_song(frecuencia_media_t, time, word, ventana_t)
    
    titulo =f"{song} Original vs Marta's Version"
    image_path = save_frecuencia(frecuencia_media_t, frecuencia_modificada, tiempo, titulo)
    return frecuencia_modificada, frecuencia_media_t, image_path
    
