from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QTextEdit
    )
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
import pandas as pd
from core.functions_v2 import leer_and_codec_info, decodec_message_in_song
from core.utils import resource_path

from PySide6.QtWidgets import QLineEdit, QDialog
from PySide6.QtMultimedia import QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtCore import QUrl
import os
from PySide6.QtMultimedia import QAudioOutput




class MainWindow(QWidget):
    def check_secret_code(self):
        code = self.secret_input.text().strip().lower()

        if code in self.secret_videos:
            video_path = self.secret_videos[code]
            popup = VideoPopup(video_path, self)
            popup.exec()
        else:
            self.terminal.append(f"Código no válido: {code}")

    def process_song(self, flag):
        self.terminal.append(f"Procesando: {flag}")

        frec_mod, frec_orig, image_path = leer_and_codec_info(flag)
        
        # ===== MOSTRAR IMAGEN =====
        pixmap = QPixmap(image_path)

        self.image_label.setPixmap(
            pixmap.scaled(
                self.image_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        binario, valores, mensaje = decodec_message_in_song(
            frec_orig, frec_mod
        )
        

        self.terminal.append("Extrayendo Binario:")
        self.terminal.append(str(binario))

        self.terminal.append("Traduccion a decimal:")
        self.terminal.append(str(valores))

        self.terminal.append("Mesnaje decodifcado:")
        self.terminal.append(mensaje)
    
    def load_songs(self):
            df = pd.read_csv("conf/canciones_mensajes_timepo.csv")
            return (
                df["song"]
                .dropna()              # elimina NaN
                .astype(str)           # asegura string
                .str.strip()           # limpia espacios
                .tolist()
            )
            
    def clear_terminal(self):
        self.terminal.clear()
        self.terminal.append("Sistema listo.")
        
        # Limpiar imagen
        self.image_label.clear()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("background:#111; color:white;")
        self.image_label.setMinimumHeight(300)
        # self.image_label.setText("Sin imagen")
        # self.image_label.setAlignment(Qt.AlignCenter)
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Audio Decoder")
        self.resize(1000, 600)

        main_layout = QHBoxLayout(self)

        # IZQUIERDA
        left_layout = QVBoxLayout()
        
        # ===== BUSCADOR SECRETO (ARRIBA IZQUIERDA) =====
        self.secret_input = QLineEdit()
        self.secret_input.setPlaceholderText("Código secreto...")

        secret_btn = QPushButton("OK")
        secret_btn.clicked.connect(self.check_secret_code)

        left_layout.addWidget(self.secret_input)
        left_layout.addWidget(secret_btn)
        
        self.secret_videos = {
            # "Arriba, Arriba, Abajo, Abajo, Izquierda, Derecha, Izquierda, Derecha, B, A, Start": resource_path("videos/konami.mp4"),
            "konami": resource_path("videos_secret/konami.mp4"),
            "geek": resource_path("videos_secret/con_amor.mp4"),
            "Geek": resource_path("videos_secret/con_amor.mp4"),
            "pedro": resource_path("videos_secret/pedro.mp4"),
            "mafin": resource_path("videos_secret/rickroll2.mp4"),
            "marloe": resource_path("videos_secret/marloe.mp4"),
            "finavalero": resource_path ("videos_secret/mafin.mp4"),
            # "Almu": 
        }

        
        songs = self.load_songs()
        for song_name in songs:
            btn = QPushButton(song_name)
            btn.clicked.connect(
                lambda _, s=song_name: self.process_song(s)
            )
            left_layout.addWidget(btn)
        
        # for i in range(16):
        #     btn = QPushButton(f"Canción {i+1}")
        #     left_layout.addWidget(btn)
        # left_layout.addStretch()

        # ===== DERECHA =====
        right_layout = QVBoxLayout()


        # Imagen (arriba)
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("background:#111; color:white;")
        self.image_label.setMinimumHeight(300)
        
        
        clear_btn = QPushButton("Limpiar terminal")
        clear_btn.clicked.connect(self.clear_terminal)

        # Terminal (abajo)
        self.terminal = QTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setStyleSheet("""
            background-color: black;
            color: #00ffcc;
            font-family: Consolas;
        """)
        self.terminal.append("Sistema listo.")

        # Añadir al layout derecho
        right_layout.addWidget(self.image_label)
        right_layout.addWidget(clear_btn)
        right_layout.addWidget(self.terminal)

        # Añadir izquierda y derecha al layout principal
        main_layout.addLayout(left_layout, 1)
        main_layout.addLayout(right_layout, 3)
        
        
class VideoPopup(QDialog):
    def _on_media_status(self, status):
        if status == QMediaPlayer.EndOfMedia:
            self.close()

    def __init__(self, video_path, parent=None):
        super().__init__(parent)
        self.setWindowTitle("🤫")
        self.resize(640, 360)

        layout = QVBoxLayout(self)

        self.video_widget = QVideoWidget()
        layout.addWidget(self.video_widget)

        # ===== MEDIA PLAYER =====
        self.player = QMediaPlayer(self)

        # ===== AUDIO OUTPUT (CLAVE) =====
        self.audio_output = QAudioOutput(self)
        self.audio_output.setVolume(0.8)  # 80%

        self.player.setAudioOutput(self.audio_output)
        self.player.setVideoOutput(self.video_widget)

        url = QUrl.fromLocalFile(os.path.abspath(video_path))
        self.player.setSource(url)

        self.player.play()
        self.player.mediaStatusChanged.connect(self._on_media_status)

