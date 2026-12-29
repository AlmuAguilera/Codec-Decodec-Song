from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel, QTextEdit
    )
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
import pandas as pd
from core.functions_v2 import leer_and_codec_info, decodec_message_in_song
from core.utils import resource_path

class MainWindow(QWidget):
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
            df = pd.read_csv(("conf/canciones_mensajes_timepo.csv"))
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
        
        