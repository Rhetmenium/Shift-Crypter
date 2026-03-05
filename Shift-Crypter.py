from PySide6.QtWidgets import QApplication,QTextEdit,QHBoxLayout,QWidget
import string,sys

LETTERS=string.ascii_lowercase

def rkm_encrypt(text,key):
    res=""
    k=[ord(c) for c in key.lower()]
    ki=0
    text=text.lower()
    for c in text:
        if c in LETTERS:
            idx=LETTERS.index(c)
            shift=(idx+k[ki%len(k)])%26
            res+=LETTERS[shift]
            k[ki%len(k)]+=1
            ki+=1
        else: res+=c
    return res

def rkm_decrypt(text,key):
    res=""
    k=[ord(c) for c in key.lower()]
    ki=0
    text=text.lower()
    for c in text:
        if c in LETTERS:
            idx=LETTERS.index(c)
            shift=(idx-k[ki%len(k)])%26
            res+=LETTERS[shift]
            k[ki%len(k)]+=1
            ki+=1
        else: res+=c
    return res

KEY="pass647"
app=QApplication([])
w=QWidget()
layout=QHBoxLayout(w)
txt_left=QTextEdit()
txt_right=QTextEdit()
layout.addWidget(txt_left)
layout.addWidget(txt_right)
updating=False

def update_left():
    global updating
    if updating: return
    updating=True
    txt_left.setPlainText(rkm_decrypt(txt_right.toPlainText(),KEY))
    updating=False

def update_right():
    global updating
    if updating: return
    updating=True
    txt_right.setPlainText(rkm_encrypt(txt_left.toPlainText(),KEY))
    updating=False

txt_left.textChanged.connect(update_right)
txt_right.textChanged.connect(update_left)

w.show()
sys.exit(app.exec())