import requests
import json

def obtem_token():
    # URL do endpoint da API configurada no Google Sheets
    url = "https://j16.COMPANY_NAME.com.br:8584/auth"  # Substitua pelo seu link

    # Dados a serem enviados para o Google Sheets
    data = {
        "login": "rpa",
        "senha": "21r09p2022a"
    }

    # Cabeçalhos (se necessário)
    headers = {
        "Content-Type": "application/json"
    }

    # Fazendo o POST
    response = requests.post(url, data=json.dumps(data), headers=headers)

    # Verifica o resultado
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro {response.status_code}: {response.text}")


def acessa_cliente(token):
   # URL do endpoint da API configurada no Google Sheets
    url = "https://j16.COMPANY_NAME.com.br:8584/busca-cliente"  # Substitua pelo seu link

    # Cabeçalhos da requisição
    headers = {
        "Authorization": f"Bearer {token}",  # Substitua pelo token ou valor dinâmico
        "Content-Type": "application/json"
    }

    # Dados do corpo da requisição
    data = {
        "codCliente": "121265"  # Substitua pelo valor desejado
    }

    # Fazendo o POST
    response = requests.post(url, data=json.dumps(data), headers=headers)

    # Verifica o resultado
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro {response.status_code}: {response.text}") 

resposta = obtem_token()
resposta = resposta["token"]

resposta_cliente = acessa_cliente(resposta)
print(resposta_cliente)