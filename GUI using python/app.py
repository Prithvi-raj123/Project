from tkinter import *
from my_db import Database
from tkinter import messagebox
from myapi import API

class NLPApp:

    def __init__(self):

        # create db object
        self.dbo = Database()
        # create api object
        self.apio = API()

        # login GUI
        self.root = Tk()
        self.root.title("EoE")
        #self.root.iconbitmap("resources/favicon.ico")
        self.root.geometry('350x600')
        self.root.configure(bg="#2C73B9")

        self.login_gui()
        self.root.mainloop()

    def login_gui(self):

        self.clear()

        heading = Label(self.root,text='EoE',bg = "#2C73B9", fg = 'white')
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana', 24, 'bold'))

        label1 = Label(self.root, text = 'Enter Email')
        label1.pack(pady=(10,10))

        
        self.email_input = Entry(self.root, width=30)
        self.email_input.pack(pady=(5,10), ipady=4)

        label2 = Label(self.root, text = 'Enter Password')
        label2.pack(pady=(10,10))
        
                
        self.password_input = Entry(self.root, width=30,show='*')
        self.password_input.pack(pady=(5,10), ipady=3)

        login_btn = Button(self.root, text='Login',width=30,height=2,
                           command=self.perform_login)
        login_btn.pack(pady=(10,10))

        label3 = Label(self.root,text='Not a member?')
        label3.pack(pady=(10,10))

        redirect_button = Button(self.root, text='Register Now',command=self.register_gui)
        redirect_button.pack(pady=(10,10))

    def register_gui(self):
        self.clear()
        heading = Label(self.root,text='EoE',bg = "#2C73B9", fg = 'white')
        heading.pack(pady=(20,20))
        heading.configure(font=('verdana', 24, 'bold'))

        label0 = Label(self.root, text = 'Enter Name')
        label0.pack(pady=(10,10))
                
                        
        self.name_input = Entry(self.root, width=30)
        self.name_input.pack(pady=(5,10), ipady=4)
        
        label1 = Label(self.root, text = 'Enter Email')
        label1.pack(pady=(10,10))
        
                
        self.email_input = Entry(self.root, width=30)
        self.email_input.pack(pady=(5,10), ipady=4)
        
        label2 = Label(self.root, text = 'Create Password')
        label2.pack(pady=(10,10))
                
                        
        self.password_input = Entry(self.root, width=30,show='*')
        self.password_input.pack(pady=(5,10), ipady=3)
        
        register_btn = Button(self.root, text='Register',width=30,height=2,
                              command=self.perform_registration)
        register_btn.pack(pady=(10,10))
        
        label3 = Label(self.root,text='Already a member?')
        label3.pack(pady=(10,10))
        
        redirect_button = Button(self.root, text='Login Now',command=self.login_gui)
        redirect_button.pack(pady=(10,10))
        

    def clear(self):
        #clear the existing gui
        for i in self.root.pack_slaves():
            i.destroy()

    def perform_registration(self):
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()

        response = self.dbo.add_data(name,email,password)

        if response:
            messagebox.showinfo('Success', 'Registration Successful. You can now login.')
        else:
            messagebox.showinfo("Email already exists")

    def perform_login(self):
        email = self.email_input.get()
        password = self.password_input.get()

        response = self.dbo.search(email,password)
        if response:
            messagebox.showinfo("Success", "Login Successful")
            self.home_gui()
        else:
            messagebox.showinfo("Error", "Incorrect email/password")

    def home_gui(self):

        self.clear()

        heading = Label(self.root,text='EoE',bg = "#2C73B9", fg = 'white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))

        sentiment_btn = Button(self.root, text="Sentiment Analysis", width=30,height=4,
                               command=self.sentiment_gui)
        sentiment_btn.pack(pady=(10,10))

        ner_btn = Button(self.root, text="Named Entity Recognition", width=30,height=4,
                                       command=self.ner_gui)
        ner_btn.pack(pady=(10,10))

        emotion_btn = Button(self.root, text="Grammar+Spelling Correction", width=30,height=4,
                                       command=self.gs_gui)
        emotion_btn.pack(pady=(10,10))

        logout_btn = Button(self.root, text="Logout", command=self.login_gui)
        logout_btn.pack(pady=(10,10))

    def sentiment_gui(self):

        self.clear()

        heading = Label(self.root,text='EoE',bg = "#2C73B9", fg = 'white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))

        heading2 = Label(self.root,text='Sentiment Analysis',bg = "#2C73B9", fg = 'white')
        heading2.pack(pady=(10,20))
        heading2.configure(font=('verdana', 20))

        label1 = Label(self.root, text="Enter the text")
        label1.pack(pady=(10,10))

        self.sentiment_input = Entry(self.root, width=50)
        self.sentiment_input.pack(pady=(5,10), ipady=4)

        sentiment_btn = Button(self.root, text="Analyse Sentiment", command=self.do_sentiment_analysis)
        sentiment_btn.pack(pady=(10,10))

        self.sentiment_result = Label(self.root, text="",bg="#2C73B9", fg='white')
        self.sentiment_result.pack(pady=(10,10))
        self.sentiment_result.configure(font=('verdana',16))

        goback_btn = Button(self.root, text="Go back", command=self.home_gui)
        goback_btn.pack(pady=(10,10))

    def do_sentiment_analysis(self):

        text = self.sentiment_input.get()
        result = self.apio.sentiment_analysis(text)

        txt = ''

        for item in result['scored_labels']:
            txt += f"{item['label']} -> {item['score']}\n"

        self.sentiment_result['text'] = txt

    def ner_gui(self):

        self.clear()

        heading = Label(self.root, text="EoE",bg = "#2C73B9", fg = 'white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))

        heading2 = Label(self.root, text="Named Entity Recognition", bg = "#2C73B9", fg = 'white')
        heading2.pack(pady=(10,20))
        heading2.configure(font=('verdana', 24))

        label1 = Label(self.root, text="Enter the text")
        label1.pack(pady=(10,10))

        self.ner_input = Entry(self.root, width=50)
        self.ner_input.pack(pady=(5,20), ipady=4)

        ner_btn = Button(self.root, text="Named Entity Recognition", command=self.do_ner_analysis)
        ner_btn.pack(pady=(10,10))

        self.ner_result = Label(self.root, text="", bg="#2C73B9", fg = 'white')
        self.ner_result.pack(pady=(10,10))
        self.ner_result.configure(font=('verdana', 16))

        go_back_btn = Button(self.root, text="Go back", command=self.home_gui)
        go_back_btn.pack(pady=(10,10))


    def do_ner_analysis(self):

        text = self.ner_input.get()
        if not text:
            messagebox.showerror("Error", "Please enter some text.")
            return
        result = self.apio.named_entity_recognition(text)

        txt = ''
        for item in result['entities']:
            txt += f"{item['start']} -> {item['end']} -> {item['type']} -> {item['text']}\n"

        self.ner_result['text'] = txt

    def gs_gui(self):

        self.clear()
        heading = Label(self.root, text="EoE", bg="#2C73B9", fg='white')
        heading.pack(pady=(30,30))
        heading.configure(font=('verdana', 24, 'bold'))

        heading2 = Label(self.root, text="Grammar+Spelling Correction", bg = "#2C73B9", fg = 'white')
        heading2.pack(pady=(10,20))
        heading2.configure(font=('verdana', 24))

        label1 = Label(self.root, text="Enter the text")
        label1.pack(pady=(10,10))


        self.gs_input = Entry(self.root, width=50)
        self.gs_input.pack(pady=(5,20), ipady=4)

        gs_btn = Button(self.root, text="Grammar+Spelling Correction", command=self.do_gs_analysis)
        gs_btn.pack(pady=(10,10))

        self.gs_result = Label(self.root, text="", bg="#2C73B9", fg = 'white')
        self.gs_result.pack(pady=(10,10))
        self.gs_result.configure(font=('verdana', 16))

        go_back_btn = Button(self.root, text="Go back", command=self.home_gui)
        go_back_btn.pack(pady=(10,10))

    def do_gs_analysis(self):

        text = self.gs_input.get()
        if not text:
            messagebox.showerror("Error", "Please enter some text.")
            return
        result = self.apio.gs_analysis(text)

        self.gs_result['text'] = result['correction']

    
nlp = NLPApp()
