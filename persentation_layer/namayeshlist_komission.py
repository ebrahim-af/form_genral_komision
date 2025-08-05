from tkinter import Tk, Button,messagebox,Label,ttk
from tkinter.ttk import Treeview
from logic_layer.logiclayer import UserBusinessLogic  #  write_database_to_treeview,read_one_form_for_komissio_logic
import datetime
import json

userbusinesslogic1=UserBusinessLogic(None)

def show_window_deatil(result):
    window_deatil=Tk()
    window_deatil.title("show deatil komission")
    dic2 = json.loads(result[1])
    change_date2 = datetime.datetime.fromtimestamp(result[0]).strftime('%Y-%m-%d  %H:%M')
    print(change_date2,dic2)
    i=0
    for key,value in dic2.items():
        label1 = Label(window_deatil, text=key)
        label1.grid(row=i, column=0, pady=5, padx=10, sticky="w")

        entry1 =ttk.Entry(window_deatil, width=70)
        entry1.grid(row=i, column=1, pady=5, padx=(0, 10), sticky="ew")
        entry1.insert(0,value)
        entry1.config(state="readonly")
        i+=1

    label1 = Label(window_deatil, text="date")
    label1.grid(row=i, column=0, pady=5, padx=10, sticky="ew")
    entry1 = ttk.Entry(window_deatil, width=70)
    entry1.grid(row=i, column=1, pady=5, padx=(0, 10), sticky="ew")
    entry1.insert(0, change_date2)
    entry1.config(state="readonly")
    window_deatil.mainloop()

def show_list_koission():
    window_show_list=Tk()
    window_show_list.title("show list")
    window_show_list.geometry("500x500")
    window_show_list.grid_columnconfigure(0, weight=1)
    window_show_list.grid_columnconfigure(1, weight=1)


    treeview = Treeview(window_show_list, columns=("date", "tite"))
    treeview.grid(row=2, column=0, columnspan=5, padx=10, pady=(0, 10), sticky="nsew")
    def show_deatil():
        if treeview.selection():
            select_id = int(treeview.selection()[0])

            result=userbusinesslogic1.read_one_form_for_komissio_logic(select_id)
            if result == True:
                print(result)
            show_window_deatil(result)

        else:
            messagebox.showinfo("not select", "please select user")

    button_show_comisson = Button(window_show_list, text="show", width=30,command=show_deatil )
    button_show_comisson.grid(row=0, column=1, pady=(35, 10), padx=(35, 10), sticky="w")
    result=userbusinesslogic1.write_database_to_treeview()

    treeview.heading("#0", text="NO")
    treeview.heading("#1", text="date")
    treeview.heading("#2", text="Title")




    def load_user_treeview(result):

            if treeview.get_children():
                treeview.delete(*treeview.get_children())

            row_number = 1
            for row in result:
                # print(row.id, row.firstname)
                change_date=datetime.datetime.fromtimestamp(row.date).strftime('%Y-%m-%d  %H:%M')
                dic1={}
                dic1=json.loads(row.json_value)

                print (dic1)
                for key,value in  dic1.items():
                    if key=='title':
                      value1=value
                      break
                    else:
                        value1=None

                treeview.insert('',
                                          'end',
                                          iid=row.id,
                                          text=row_number,
                                          values=(change_date, value1)
                                          )
                row_number += 1

    load_user_treeview(result)