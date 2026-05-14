import requests

cep = input("Digite o CEP: ")

resposta_api = requests.get(f"http://viacep.com.br/ws/{cep}/json/")
print(resposta_api.json())

dados = (resposta_api.json())

print("CEP:", dados.get("cep"))
print("Logradouro:", dados.get("logradouro"))
print("Complemento:", dados.get("complemento"))
print("Bairro:", dados.get("bairro"))
print("Cidade:", dados.get("localidade"))
print("Estado:", dados.get("uf"))