from tkinter import Tk,Label,Entry,Button,messagebox
from logic_layer.logiclayer import  UserBusinessLogic  # dic_to_json
from persentation_layer.namayeshlist_komission import show_list_koission



userbusinesslogic2 = UserBusinessLogic(1)
class form:
    pass

commission_form = form()

def showlist():
    show_list_koission()


def start_form_1():
    window = Tk()
    window.geometry("550x100")
    window.title ("komisson")

    button_create_komission = Button(window, text="creator", width=30,command=crate_attribut)
    button_create_komission.grid(row=0, column=0, pady=(35, 10), padx=(35, 10), sticky="e")

    button_show_comisson = Button(window, text="show", width=30,command=showlist)
    button_show_comisson.grid(row=0, column=1, pady=(35, 10), padx=(35, 10), sticky="w")

    window.mainloop()

def show_commiison_form():
    window_insert_attrbut=Tk()
    window_insert_attrbut.title("window_insert_attrbut")
    window_insert_attrbut.geometry("550x500")
    i=0
    list_entry=[]
    for key,value in commission_form.__dict__.items():
        label1=Label(window_insert_attrbut,text=key)
        label1.grid(row=i,column=0, pady=5, padx=10,sticky="w")

        entry1=Entry(window_insert_attrbut,width=70)
        # entry1.insert(0, value)
        entry1.grid(row=i, column=1, pady=5, padx=(0,10) ,sticky="w")
        list_entry.append(entry1)
        i+=1

    def get_from_entry():
        i=0
        for key in commission_form.__dict__:
            entry=list_entry[i]
            value=entry.get()
            commission_form.__dict__[key]=value
            i+=1
        print(commission_form.__dict__)
        # json_value=json.dumps(commission_form.__dict__)
        dic1=commission_form.__dict__
        result=userbusinesslogic2.dic_to_json(dic1)       # etsal be laeh logic
        if result:
            window_insert_attrbut.destroy()






    button_attribut_insert = Button(window_insert_attrbut, text="creator", width=25,command=get_from_entry)
    button_attribut_insert.grid(row=i, column=1, pady=(0, 10), padx=(0, 10), sticky="e")

def crate_attribut():
    window_attribut = Tk()
    window_attribut.geometry("550x100")
    window_attribut.title ( "attributes creator")

    label_attribut = Label(window_attribut, text="attribiut")
    label_attribut.grid(row=0, column=0, pady=10, padx=10, sticky="e")

    entry_attribut=Entry(window_attribut,width=70)
    entry_attribut.grid(row=0, column=1,  pady=10, padx=10, sticky="e")

    def split_entrylist():
        if len(entry_attribut.get())==0:
            messagebox.showinfo("Error","باید تکس باکس پر سود")
        else:
            attributs =entry_attribut.get().split(",")
            if not( "title" in attributs):
                messagebox.showinfo("Error", "باید یکی از اتریبیوت ها حتما title باشد")
                return False
            for attribut1 in attributs:
                setattr(commission_form,attribut1,"")
            show_commiison_form()
            window_attribut.destroy()

    button_attribut = Button(window_attribut,text="creator",width=25 ,command=split_entrylist)
    button_attribut.grid(row=1, column=1, pady=(0,10), padx=(0,10), sticky="e")

    button_attribut = Button(window_attribut, text="goto start", width=25,command=window_attribut.destroy)
    button_attribut.grid(row=1, column=1, pady=(0, 10), padx=(0, 10), sticky="w")

    window_attribut.mainloop()



