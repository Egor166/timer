from time import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *
import time

app = QApplication([])

watch_win = QWidget()
watch_win.resize(400,400)

#display = QTextEdit()
#display.setReadOnly(True)
text = QLabel('t')
#sec = 0
#minut = 0
#hour = 0




main_layout = QVBoxLayout()
main_layout.addWidget(text)
watch_win.setLayout(main_layout)





watch_win.show()
app.exec_()



