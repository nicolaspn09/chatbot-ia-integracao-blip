import requests


def consulta_ol():
    # URL base da API
    base_url = "https://script.google.com/macros/s/AKfycbxKQjZhEJTficAMkkyztGzlv48rFV4n7mPlBPrggQpb5AM52n-vzRn62GRnvdfOy2gTvg/exec"

    # Parâmetros da URL
    params = {
        "autenticar": "11A9CFCF71642E8C51C24744456EABC8B86A62165916038365ED193F2A8C436C3323E8D49A523646C1118A1BAE79BD77B22127D550F4A9545D5C6D5C7F1D4A89",
        "action": "getIndustria",
        "segmento": "GENÉRICOS", # GENÉRICOS, PERFUMARIAS OU MEDICAMENTOS
        "industria": "EMS"
    }

    # Fazendo a requisição GET
    response = requests.get(base_url, params=params)

    # Verifica o status e trata a resposta
    if response.status_code == 200:
        try:
            # Tenta interpretar como JSON
            json_data = response.json()
            print("Resposta da API (JSON):", json_data)
        except requests.exceptions.JSONDecodeError:
            # Se não for JSON, exibe o conteúdo bruto
            print("Resposta da API (Texto):", response.text)
    else:
        print(f"Erro {response.status_code}: {response.text}")


def consulta_prazos():
    # URL base da API
    base_url = "https://script.google.com/macros/s/AKfycbxKQjZhEJTficAMkkyztGzlv48rFV4n7mPlBPrggQpb5AM52n-vzRn62GRnvdfOy2gTvg/exec"

    # Parâmetros da URL
    params = {
        "autenticar": "11A9CFCF71642E8C51C24744456EABC8B86A62165916038365ED193F2A8C436C3323E8D49A523646C1118A1BAE79BD77B22127D550F4A9545D5C6D5C7F1D4A89",
        "action": "getPrazo",
        "segmento": "GENÉRICOS",
        "cdol": "463" # A leitura vem do método consulta_ol()
    }

    # Fazendo a requisição GET
    response = requests.get(base_url, params=params)

    # Verifica o status e trata a resposta
    if response.status_code == 200:
        try:
            # Tenta interpretar como JSON
            json_data = response.json()
            print("Resposta da API (JSON):", json_data)
        except requests.exceptions.JSONDecodeError:
            # Se não for JSON, exibe o conteúdo bruto
            print("Resposta da API (Texto):", response.text)
    else:
        print(f"Erro {response.status_code}: {response.text}")


consulta_ol()
consulta_prazos()