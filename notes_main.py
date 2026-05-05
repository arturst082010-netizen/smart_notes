import json
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import  QApplication, QLabel, QWidget, QPushButton, QVBoxLayout, QMessageBox, QRadioButton, QHBoxLayout, QLineEdit, QTextEdit, QListWidget

TEGS = None
NOTES = None

with open('Mynotes.json', 'r', encoding= 'utf-8') as file:
    data = json.load(file)
def create_notes():
    global text_note, tegs, list_notes, data, alist_notes
    text = text_note.toPlainText()
    data.append({'note' : text, 'tegs' : tegs})
    alist_notes.append(text)
    note_save_file(data)
    list_notes.addItem(text)
    victory_win = QMessageBox()
    victory_win.setText('Заметка создана')
    victory_win.exec_()
def show_note(item):
    print(item.text())
    victory_win = QMessageBox()
    victory_win.setText('Hello!')
    victory_win.exec_()
def del_note():
    global list_notes, alist_notes, NOTES, data
    note_to_del = alist_notes.index(NOTES.text())
    list_notes.takeItem(note_to_del)
    alist_notes.pop(note_to_del)
    i = search()
    data.pop(i)   
    note_save_file(data)
    victory_win = QMessageBox()
    victory_win.setText('Заметка удалена')
    victory_win.exec_()
def save_note():
    global data, NOTES, text_note, tegs
    text = text_note.toPlainText()
    i = search()
    data[i]['note'] = text
    data[i]['tegs'] = tegs      
    note_save_file(data)
    NOTES.setText(text)
    victory_win = QMessageBox()
    victory_win.setText('Заметка успешно сохранена')
    victory_win.exec_()
def add_to_note():
    global tegs, name_teg, list_tegs
    tegs.append(name_teg.text())
    list_tegs.addItem(name_teg.text())
    victory_win = QMessageBox()
    note_save_file(data)
    victory_win.setText('Тег добавлен')
    victory_win.exec_()
def remove_from_teg():
    global list_tegs, TEGS, tegs
    list_tegs.takeItem(TEGS)
    tegs.pop(TEGS)
    victory_win = QMessageBox()
    victory_win.setText('Тег удален')
    note_save_file(data)
    victory_win.exec_()
def search_notes():
    global data, name_teg, list_notes, alist_notes
    alist_notes.clear()
    list_notes.clear()
    if name_teg.text():
        for i, item in enumerate(data):
            if name_teg.text() in item['tegs']:
                alist_notes.append(item['note'])
    else:
        for item in data:
            alist_notes.append(item['note'])
    victory_win = QMessageBox()
    list_notes.addItems(alist_notes)
    victory_win.setText('Начинаем поиск')
    victory_win.exec_()
def tegs_function(item):
    global  tegs, TEGS
    TEGS = tegs.index(item.text())
def notes_function(item):
    global NOTES, text_note, tegs, list_tegs
    NOTES = item
    text_note.setText(NOTES.text())
    i = search()   
    tegs = data[i]['tegs']
    list_tegs.clear()
    list_tegs.addItems(tegs)
            
def note_save_file(item):
    with open('Mynotes.json', 'w',encoding= 'utf-8') as file:
        json.dump(item, file, ensure_ascii= False, indent= 4)
def search():
    global data, NOTES
    for i, item in enumerate(data, start = 0):
        if item['note'] == NOTES.text():   
            return i




app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Умные заметки')
# n.clicked.connect(show_win)

line1 = QVBoxLayout()
line2 = QVBoxLayout()
layoutH1 = QHBoxLayout()

text_note = QTextEdit()
line1.addWidget(text_note)

alist_notes = []
for item in data:
    alist_notes.append(item['note'])
list_notesLabel = QLabel('Список заметок')
list_notes =  QListWidget()
list_notes.itemClicked.connect(notes_function)
list_notes.addItems(alist_notes) 
line2.addWidget(list_notesLabel)
line2.addWidget(list_notes)
layoutH1.addLayout(line1)
layoutH1.addLayout(line2)
button = QPushButton('Cоздать заметку')
button.clicked.connect(create_notes)
button1 = QPushButton('Удалить заметку')
button1.clicked.connect(del_note)
button2 = QPushButton('Сохранить заметку')
button2.clicked.connect(save_note)
line2.addWidget(button)
line2.addWidget(button1)
line2.addWidget(button2)
lable_tegs = QLabel('Список тегов')
tegs = []
list_tegs = QListWidget()
list_tegs.addItems(tegs)
list_tegs.itemClicked.connect(tegs_function)
name_teg = QLineEdit()
line2.addWidget(lable_tegs)
line2.addWidget(list_tegs)
line2.addWidget(name_teg)
button3 = QPushButton('Добавить к заметке')
button3.clicked.connect(add_to_note)
button4 = QPushButton('Открепть от  заметки')
button4.clicked.connect(remove_from_teg)
button5 = QPushButton('Искать заметки по тегу')
button5.clicked.connect(search_notes)
line2.addWidget(button3)
line2.addWidget(button4)
line2.addWidget(button5)



main_win.setLayout(layoutH1)
main_win.show()
app.exec_()
