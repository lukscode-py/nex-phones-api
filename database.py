import json

with open('./database/phone.json', "r", encoding="utf-8") as dataphones:
    database = json.load(dataphones)

def pesquisar_model(model):  # Pesquisa ficha com base em modelo
    celularestotais = []
    modelos_adicionados = set()  # Para evitar duplicados

    for marca in database:
        for modelo in marca["devices"]:
            if model.lower() in modelo["model_name"].lower():
                if modelo["model_name"] not in modelos_adicionados:
                    celularestotais.append(modelo)
                    modelos_adicionados.add(modelo["model_name"])

    return celularestotais



def pesquisar_modelo_unic(model): # Retorna primeiro modelo encotrado no banco de dados
    for marca in database:
        for modelo in marca["devices"]:
            if model.lower() in modelo["model_name"].lower():
               return modelo



def pesquisar_marca(marca_device): # Retorna lista de marcas com nome de entra
    celulares = []
    celulares_add = set() # Evita de dupilacacoes de nomes de marcas no decionario
    for marca in database:
       if marca_device.lower() in marca["brand_name"].lower():
          if not marca["brand_name"] in celulares_add:
             celulares.append(marca)
             celulares_add.add(marca["brand_name"])
    return celulares