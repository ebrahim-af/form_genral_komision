import sqlite3
import time
from common.data_komisson_class import Komisson_Class

class DataAccessLayer:
    def __init__(self):
        pass
    def save_json_to_bank(self,json_value):
        date=time.time()
        with sqlite3.connect("komision_genralform.db")as connection:
            cursor=connection.cursor()
            cursor.execute("""INSERT INTO forms (
                          
                          date,
                          discription_json
                      )
                      VALUES (
                          
                          ?,
                          ?
                      );""",[date,json_value]
                                        )
            connection.commit()
        return True

    def read_komissionlist_from_bank(self):
        with sqlite3.connect("komision_genralform.db") as connection:
            cursor = connection.cursor()
            cursor.execute("""
                                        SELECT id,
                                       date,
                                       discription_json
                                  FROM forms;
                                
                                        """)
            rows=cursor.fetchall()
            lsit_data=[]
            for row in rows:
                # contact = Contact(row[0], row[1], row[2], row[3])
                komission = Komisson_Class(*row)
                lsit_data.append(komission)

            return lsit_data


    def read_one_form_for_komissio(self,select_id):
        with sqlite3.connect("komision_genralform.db") as connection:
            cursor = connection.cursor()
            cursor.execute("""
                                        SELECT 
                                       date,
                                       discription_json
                                  FROM forms where id=?;
    
                                        """,[select_id])
            result = cursor.fetchone()
            print(result)
            return result