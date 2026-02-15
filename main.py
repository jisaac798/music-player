import sys
import os
from PySide6.QtWidgets import *

from PySide6.QtMultimedia import *

from PySide6.QtGui import *
from PySide6.QtCore import *

class Ventana(QMainWindow):

    def __init__(self):
        super().__init__()
        self.inicializarUI()
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.current_music_folder = ""
        self.prayer = None
        with open('D:/jisaac/python/Proyecto feria tec/grupo de la grace/estilos.css', 'r') as file:
            style = file.read()
        self.setStyleSheet(style)


    def inicializarUI(self):
        self.setMinimumWidth(400)
        self.setMinimumHeight(235)
        self.setWindowTitle("reproductor")
        self.generate_main_window()
        self.create_dock()
        self.create_action()
        self.create_menu()
        self.show()
    
    def generate_main_window(self):
        tab_bar = QTabWidget(self)
        self.reproductor_container = QWidget()
        self.settings_container = QWidget()
        tab_bar.addTab(self.reproductor_container, "reproductor")
        tab_bar.addTab(self.settings_container, "configuracion")
        self.setWindowIcon(QIcon("D:\jisaac\python\Proyecto feria tec\grupo de la grace\Imagenes\Jeanne d'arc (alter).png"))

        self.generate_reproductor_tab()
        #self.generate_settings_tab()
        
        tab_h_box = QHBoxLayout()
        tab_h_box.addWidget(tab_bar)

        main_container = QWidget()
        main_container.setLayout(tab_h_box)
        self.setCentralWidget(main_container)

    def generate_reproductor_tab(self):

        main_v_box = QVBoxLayout()
        buttons_h_box = QHBoxLayout()

        song_image = QLabel()
        pixmap = QPixmap("D:\jisaac\python\Proyecto feria tec\grupo de la grace\Imagenes\Jeanne d'arc (alter).png")
        song_image.setPixmap(pixmap)

        button_repeat = QPushButton()
        button_repeat.setObjectName('button_repeat')
        button_repeat.setFixedSize(45,45)
        button_before = QPushButton()
        button_before.setObjectName('button_before')
        button_before.setFixedSize(45,45)
        button_play = QPushButton()
        button_play.setObjectName('button_play')
        button_play.setFixedSize(54,54)
        button_next = QPushButton()
        button_next.setObjectName('button_next')
        button_next.setFixedSize(45,45)
        button_random = QPushButton()
        button_random.setObjectName('button_random')
        button_random.setFixedSize(45,45)
        buttons_h_box.addWidget(button_repeat)
        buttons_h_box.addWidget(button_before)
        buttons_h_box.addWidget(button_play)
        buttons_h_box.addWidget(button_next)
        buttons_h_box.addWidget(button_random)
        buttons_container = QWidget()
        buttons_container.setLayout(buttons_h_box)

        main_v_box.addWidget(song_image)
        main_v_box.addWidget(buttons_container)

        self.reproductor_container.setLayout(main_v_box)

    def create_action(self):

        self.lista_musica_action = QAction("lista musica", self, checkable = True)
        self.lista_musica_action.setShortcut(QKeySequence("Ctrl+L"))
        self.lista_musica_action.setStatusTip("Aquí puede listar la musica")
        self.lista_musica_action.triggered.connect(self.music_list)
        self.lista_musica_action.setChecked(True)
        
        self.open_folder_music_action = QAction("Abrir Carpeta", self, checkable = True)
        self.open_folder_music_action.setShortcut(QKeySequence("Ctrl+O"))
        self.open_folder_music_action.setStatusTip("Abre tu carpeta de musica")
        self.open_folder_music_action.triggered.connect(self.open_folder_music)
        

    def create_menu(self):

        menu_open = self.menuBar().addMenu("File")
        menu_open.addAction(self.open_folder_music_action)

        menu_view = self.menuBar().addMenu("View")
        menu_view.addAction(self.lista_musica_action)


    def create_dock(self):
        self.songs_list = QListWidget()
        self.dock = QDockWidget()
        self.dock.setWindowTitle("Lista de Canciones")
        self.dock.setAllowedAreas(
            Qt.DockWidgetArea.LeftDockWidgetArea  |
            Qt.DockWidgetArea.RightDockWidgetArea  |
            Qt.DockWidgetArea.AllDockWidgetAreas
        )
        self.songs_list.itemSelectionChanged.connect(self.handle_song_selection)
        self.dock.setWidget(self.songs_list)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.dock)


    def music_list(self):
        if self.lista_musica_action.isChecked():
            self.dock.show()
        else:
            self.dock.hide()
        

    def open_folder_music(self):
        initial_dir = QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.MusicLocation)
        self.current_music_folder = QFileDialog.getExistingDirectory(None, "Selecciona una carpeta", initial_dir)
        icon = QIcon('D:/jisaac/python/Proyecto feria tec/grupo de la grace/Imagenes/auriculares.png')
        for archivo in os.listdir(self.current_music_folder):
            ruta_archivo = os.path.join(self.current_music_folder, archivo)
            if ruta_archivo.endswith(".mp3"):
                item = QListWidgetItem(archivo)
                item.setIcon(icon)
                self.songs_list.addItem(item)

    
    def create_prayer(self):
        if self.prayer:
            self.prayer.deleteLater()
        print(self)
        self.prayer = QMediaPlayer()
        self.audioOutput = QAudioOutput()
        self.prayer.setAudioOutput(self.audioOutput)
        self.prayer.mediaStatusChanged.connect(self.media_status_changed)
        self.audioOutput.setVolume(1.0)


    #SLOT HANDLING


    def media_status_changed(self, status):
        print("status: ", status)
        if status == QMediaPlayer.MediaStatus.LoadedMedia:
            self.prayer.play()


    def handle_song_selection(self):
        selected_item = self.songs_list.currentItem()
        if selected_item:
            song_name = selected_item.data(0)
            song_folder_path = os.path.join(self.current_music_folder, song_name)
            self.create_prayer()
            #Reproducir cancion con el path que le paso
            source = QUrl.fromLocalFile(song_folder_path)
            self.prayer.setSource(source)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = Ventana()
    sys.exit(app.exec())