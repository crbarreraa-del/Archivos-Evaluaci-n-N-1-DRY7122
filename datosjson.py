import json

# Abre el archivo myfile.json y lo asigna a json_file 
with open('myfile.json', 'r') as json_file:
    # Carga el archivo JSON en un string llamado ourjson 
    ourjson = json.load(json_file)

# Imprime el valor del token y el tiempo de caducidad 
print("Valor del Token: " + ourjson['token'])
print("Tiempo restante antes de caducar (segundos): " + str(ourjson['expires']))