import configuration
import requests
import data

def get_docs():
    return requests.get(configuration.URL_SERVICE + configuration.DOC_PATH)

response = get_docs()
#print(response.status_code)

def get_logs():
    return requests.get(configuration.URL_SERVICE + configuration.LOG_MAIN_PATH)

response1 = get_logs()
params = {"count": 20}
#print(response1.status_code)
#print(response1.headers)

def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)

def post_new_user(body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,  # inserta la dirección URL completa
                         json=body,  # inserta el cuerpo de solicitud
                         headers=data.headers)  # inserta los encabezados

response2 = post_new_user(data.user_body)
#print(response2.status_code)
#print(response2.json())

def post_products_kits(product_ids):
    return requests.post(configuration.URL_SERVICE + configuration.PRODUCTS_KITS_PATH,
                            json=product_ids,
                            headers=data.headers)
response3 = post_products_kits(data.product_ids)
#print(response3.status_code)
#print(response3.json())

#def get_users_table():
#   return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)
