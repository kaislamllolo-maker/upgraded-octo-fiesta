from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename 
window = Tk()
window.title('TE')
window.geometry('600x400')
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)
def OFI():
    file = askopenfilename(filetypes=[('Text Files', '*.txt'), ('All files','*.*')])
    if not file:
        return
    txt_edit.delete(1.0, END)
    with open(file, 'r') as input_file:
        text = input_file.read()
        txt_edit.insert(END, text)
        input_file.close()
    window.title(f"TE - {file}")
def SFA():
    file = asksaveasfilename(defaultextension='.txt', filetypes=[('Text Files', '*.txt'), ('All Files', '*.*')])
    if not file:
        return
    with open(file, 'w') as output_file:
        text = txt_edit.get(1.0, END)
        output_file.write(text)
        window.title(f'TE - {file}')
txt_edit = Text(window)
fr_buttons = Frame(window, relief=RAISED, bd=2)
btn_open = Button(fr_buttons, text='Open', command=OFI)
btn_save = Button(fr_buttons, text='Save As', command=SFA)
btn_open.grid(row=0,  column=0, sticky='ew', padx=5, pady=5)
btn_save.grid(row=1, column=0, sticky='ew', padx=5)
fr_buttons.grid(row=0, column=0, sticky='ns')
txt_edit.grid(row=0, column=1, sticky='nesw')
window.mainloop()