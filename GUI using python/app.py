from tkinter import *

class NLPApp:

    def __init__(self):

        # login GUI
        self.root = Tk()
        self.root.title("EoE")
        self.root.iconbitmap("resources/favicon.ico")
        self.root.geometry('350x600')
        self.root.configure(bg="#2C73B9")

        self.login_gui()
        self.root.mainloop()

    def login_gui(self):

        heading = Label(self.root,text='EoE',bg = "#2C73B9", fg = 'white')
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana', 24, 'bold'))

        label1 = Label(self.root, text = 'Enter Email')
        label1.pack(pady=(10,10))

        self.email_input = Entry(self.root)
        self.email_input.pack(pady=(5,10))

nlp = NLPApp()