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

from PySide6.QtWidgets import QScrollArea, QApplication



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
        QApplication.processEvents()

        try:
            frec_mod, frec_orig, image_path = leer_and_codec_info(flag)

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

            self.terminal.append("Traducción a decimal:")
            self.terminal.append(str(valores))

            self.terminal.append("Mensaje decodificado:")
            self.terminal.append(mensaje)

        except Exception as e:
            self.terminal.append("❌ Error durante el procesamiento")
            self.terminal.append(str(e))

    
    def load_songs(self):
            df = pd.read_csv(resource_path("data/canciones_mensajes_timepo.csv"))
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
        self.image_label.setMinimumHeight(350)
        # self.image_label.setText("Sin imagen")
        # self.image_label.setAlignment(Qt.AlignCenter)
    
    def __init__(self):
        super().__init__()
        self.setStyleSheet("""
            QWidget {
                background-color: #0f1115;
                color: #e6e6e6;
                font-family: Segoe UI;
                font-size: 13px;
            }

            QPushButton {
                background-color: #1f2933;
                border: 1px solid #2e3a46;
                border-radius: 6px;
                padding: 6px 10px;
            }

            QPushButton:hover {
                background-color: #2c3a48;
            }

            QPushButton:pressed {
                background-color: #111827;
            }

            QLineEdit {
                background-color: #111827;
                border: 1px solid #2e3a46;
                border-radius: 6px;
                padding: 6px;
            }

            QTextEdit {
                background-color: #020617;
                border: 1px solid #1e293b;
                border-radius: 6px;
                font-family: Consolas;
                font-size: 12px;
                color: #22d3ee;
            }
            """)
        title = QLabel("🎵 Audio Decoder")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            padding: 10px;
        """)
        
        main_layout = QHBoxLayout(self)

        # IZQUIERDA
        left_layout = QVBoxLayout()
        left_layout.addWidget(title)
        
        secret_container = QVBoxLayout()
        self.secret_input = QLineEdit()
        self.secret_input.setPlaceholderText("Código secreto...")
        secret_container.addWidget(self.secret_input)
        secret_btn = QPushButton("Search")
        secret_btn.clicked.connect(self.check_secret_code)

        self.secret_videos = {
            "konami": resource_path("videos_secret/konami.mp4"),
            "geek": resource_path("videos_secret/con_amor.mp4"),
            "pedro": resource_path("videos_secret/pedro.mp4"),
            "mafin": resource_path("videos_secret/rickroll2.mp4"),
            "marloe": resource_path("videos_secret/marloe.mp4"),
            "finavalero": resource_path("videos_secret/mafin.mp4"),
            "noemi": resource_path("videos_secret/noemi.mp4"),
            "martadelareina": resource_path("videos_secret/martadelareina.mp4"),
            "howwedoit": resource_path("videos_secret/howwedoit.mp4"),
            "illescas": resource_path("videos_secret/illescas_pt1.mp4"),
            "sarita": resource_path("videos_secret/quesarita.mp4"),
            "hotelito": resource_path("videos_secret/illescas.mp4"),
            "almudena": resource_path("videos_secret/almu.mp4"),
            "fina": resource_path("videos_secret/aguantaqueyaquedapoco.mp4"),
            "marta": resource_path("videos_secret/perotodosicambio.mp4"),
        }
        
        secret_container.addWidget(secret_btn)
        left_layout.addLayout(secret_container)
        
        songs = self.load_songs()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        songs_widget = QWidget()
        songs_layout = QVBoxLayout(songs_widget)
        songs_layout.setSpacing(6)

        for song_name in songs:
            btn = QPushButton(song_name)
            btn.setStyleSheet("text-align: left;")
            btn.clicked.connect(lambda _, s=song_name: self.process_song(s))
            songs_layout.addWidget(btn)

        songs_layout.addStretch()
        scroll.setWidget(songs_widget)

        left_layout.addWidget(scroll)
        
        # ===== DERECHA =====
        right_layout = QVBoxLayout()
        self.image_label = QLabel()
        
        self.image_label.setStyleSheet("""
            QLabel {
                background-color: #020617;
                border: 1px dashed #334155;
                border-radius: 8px;
            }
            """)
        self.image_label.setText("Sin imagen")

        # Imagen (arriba)
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("background:#111; color:white;")
        self.image_label.setMinimumHeight(350)
        

        clear_btn = QPushButton("Limpiar terminal")
        clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #7c2d12;
            }
            QPushButton:hover {
                background-color: #9a3412;
            }
            """)
        clear_btn.clicked.connect(self.clear_terminal)

        # Terminal (abajo)
        self.terminal = QTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setStyleSheet("""
            background-color: black;
            color: #00ffcc;
            font-family: Consolas;
        """)
        self.terminal.append("════════════════════════════")
        self.terminal.append(" Sistema listo")
        self.terminal.append("════════════════════════════")


        # Añadir al layout derecho
        right_layout.addWidget(self.image_label, 4)   # Imagen grande
        right_layout.addWidget(clear_btn, 0)          # Botón mínimo
        right_layout.addWidget(self.terminal, 2)      # Terminal más pequeña

        # Añadir izquierda y derecha al layout principal
        main_layout.addLayout(left_layout, 1)
        main_layout.addLayout(right_layout, 3)
        
        
class VideoPopup(QDialog):
    def _on_media_status(self, status):
        if status == QMediaPlayer.EndOfMedia:
            self.close()

    def __init__(self, video_path, parent=None):
        
        super().__init__(parent)
        self.setStyleSheet("""
        QDialog {
            background-color: black;
        }
        """)
        self.setWindowFlags(self.windowFlags() | Qt.FramelessWindowHint)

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




        
        
        
        
