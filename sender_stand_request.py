import configuration
import requests



def get_docs():
    
    return requests.get(configuration.URL_SERVICE + configuration.DOC_PATH, params={"count":20})





def get_logs():
    return requests.get(configuration.URL_SERVICE + configuration.LOG_MAIN_PATH)


def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)
import data 
# Определение функции post_new_user для отправки POST-запроса на создание нового пользователя
def post_new_user(body):
    
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body,
                         headers=data.headers)
def post_products_kits(products_ids):
    return requests.post(configuration.URL_SERVICE + configuration.PRODUCTS_KITS_PATH, json=products_ids)

