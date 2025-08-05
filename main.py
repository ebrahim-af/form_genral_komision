from persentation_layer.class_form import start_form_1
from data_access_layer.data_access import DataAccessLayer
from logic_layer.logiclayer import UserBusinessLogic


dataaccesslayer=DataAccessLayer()
userbusinesslogic=UserBusinessLogic(dataaccesslayer)

start_form_1()


