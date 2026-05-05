from PyQt5 import QtCore, QtWidgets
import json
from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QVBoxLayout, QMessageBox, QRadioButton, QHBoxLayout, QLineEdit, QTextEdit, QListWidget

class  MyWindow(QtWidgets.QWidget):
    def __init__(self,  parent = None):
        QtWidgets.QWidget.__init__(self, parent)
        self.add_info()
        self.line1 = QVBoxLayout()
        self.line2 = QVBoxLayout()
        self.vertik = QHBoxLayout()
        self.text_note = QTextEdit()
        self.line1.addWidget(self.text_note)
        self.list_notesLabel = QLabel('Список заметок')
        self.list_notes =  QListWidget()
        self.list_notes.itemClicked.connect(self.notes_function)
        self.list_notes.addItems(self.alist_notes) 
        self.line2.addWidget(self.list_notesLabel)
        self.line2.addWidget(self.list_notes)
        self.setLayout(self.vertik)
        self.vertik.addLayout(self.line1)
        self.vertik.addLayout(self.line2)
        self.button = QPushButton('Cоздать заметку')
        self.button.clicked.connect(self.create_notes)
        self.button1 = QPushButton('Удалить заметку')
        self.button1.clicked.connect(self.del_note)
        self.button2 = QPushButton('Сохранить заметку')
        self.button2.clicked.connect(self.save_note)
        self.lable_tegs = QLabel('Список тегов')
        self.list_tegs = QListWidget()
        self.list_tegs.itemClicked.connect(self.tegs_function)
        self.list_tegs.addItems(self.tegs)
        self.name_teg = QLineEdit()
        self.button3 = QPushButton('Добавить к заметке')
        self.button3.clicked.connect(self.add_to_note)
        self.button4 = QPushButton('Открепть от  заметки')
        self.button4.clicked.connect(self.remove_from_teg)
        self.button5 = QPushButton('Искать заметки по тегу')
        self.button5.clicked.connect(self.search_notes)
        self.line2.addWidget(self.button)
        self.line2.addWidget(self.button1)
        self.line2.addWidget(self.button2)
        self.line2.addWidget(self.lable_tegs)
        self.line2.addWidget(self.list_tegs)
        self.line2.addWidget(self.name_teg)
        self.line2.addWidget(self.button3)
        self.line2.addWidget(self.button4)
        self.line2.addWidget(self.button5)
        self.TEGS = None
        self.NOTES = None
        

    def add_info(self):
        self.alist_notes = []
        self.read_json()
        self.tegs = []
        for item in self.data:
            self.alist_notes.append(item['note'])
    def read_json(self):
        with open('Mynotes.json', 'r', encoding= 'utf-8') as file:
            self.data = json.load(file)
    def create_notes(self):
        text = self.text_note.toPlainText()
        self.data.append({'note' : text, 'tegs' : list(self.tegs)})
        self.alist_notes.append(text)
        self.note_save_file()
        self.list_notes.addItem(text)
        self.frame('Заметка создана')

    def del_note(self):
        note_to_del = self.alist_notes.index(self.NOTES.text())
        self.list_notes.takeItem(note_to_del)
        self.alist_notes.pop(note_to_del)
        i = self.search()
        self.data.pop(i)   
        self.note_save_file()
        self.frame('Заметка удалена')
    def save_note(self):
        text = self.text_note.toPlainText()
        i = self.search()
        self.data[i]['note'] = text
        self.data[i]['tegs'] = self.tegs      
        self.note_save_file()
        self.NOTES.setText(text)
        self.frame('Заметка успешно сохранена')

    def add_to_note(self):
        self.tegs.append(self.name_teg.text())
        self.list_tegs.addItem(self.name_teg.text())
        self.frame('Тег добавлен')

    def remove_from_teg(self):
        self.list_tegs.takeItem(self.TEGS)
        self.tegs.pop(self.TEGS)
        self.frame('Тег удален')

    def tegs_function(self, item):
        self.TEGS = self.tegs.index(item.text())

    def notes_function(self, item):
        self.NOTES = item
        self.TEGS = None
        self.text_note.setText(self.NOTES.text())
        i = self.search()   
        self.tegs = self.data[i]['tegs']
        self.list_tegs.clear()
        self.list_tegs.addItems(self.tegs)

    def search(self):
        for i, item in enumerate(self.data, start = 0):
            if item['note'] == self.NOTES.text():   
                return i   

    def search_notes(self):
        self.alist_notes.clear()
        self.list_notes.clear()
        if self.name_teg.text():
            for i, item in enumerate(self.data):
                if self.name_teg.text() in item['tegs']:
                    self.alist_notes.append(item['note'])
        else:
            for item in data:
                self.alist_notes.append(item['note'])
        self.list_notes.addItems(self.alist_notes)
        self.frame('Начинаем поиск')
        

    @staticmethod
    def frame(text):
        victory_win = QMessageBox()
        victory_win.setText(text)
        victory_win.exec_()

    def note_save_file(self):
        with open('Mynotes.json', 'w',encoding= 'utf-8') as file:
            json.dump(self.data, file, ensure_ascii= False, indent= 4)
    


import sys
app = QApplication(sys.argv)
win = MyWindow()
win.setWindowTitle('Мое окно')
win.show()
sys.exit(app.exec_())
