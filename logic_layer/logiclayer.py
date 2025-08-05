import json
# from data_access_layer.data_access.DataAccessLayer import save_json_to_bank ,read_komissionlist_from_bank,read_one_form_for_komissio

class UserBusinessLogic:
    def __init__(self,dataaccesslayer):
        self.dataaccesslayer=dataaccesslayer
    def dic_to_json(self,dic):
        json_value = json.dumps(dic)
        t=self.dataaccesslayer.save_json_to_bank(json_value)
        # save_json_to_bank(json_value)
        if t:
            return True

    def write_database_to_treeview(self):
        result=self.dataaccesslayer.read_komissionlist_from_bank()
        # result=read_komissionlist_from_bank()
        return result

    def read_one_form_for_komissio_logic(self,select_id):
        result=self.dataaccesslayer.read_one_form_for_komissio(select_id)
        # result=read_one_form_for_komissio(select_id)
        return result
