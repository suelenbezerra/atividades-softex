import mysql.connector
import requests

def consultar_cep(cep):
    if len(cep) != 8:
        print("CEP inválido")
        return
    dados = buscar_dados_banco(cep.replace("-", ""))
    if dados is None:
        url = (f"https://viacep.com.br/ws/{cep}/json/")
        resposta = requests.get(url)

        if resposta.status_code == 200:
            dados = resposta.json()

            if "erro" in dados:
                print("CEP não encontrado")
                return
            else:
                print("RESULTADO - VIACEP: ")
                print(f"CEP: {dados['cep']}")
                print(f"Logradouro: {dados['logradouro']}")
                print(f"Bairro: {dados['bairro']}")
                print(f"Cidade: {dados['localidade']}")
                print(f"Estado: {dados['uf']}")
                inserir_dados_banco(dados)
        else:
            print("Erro ao consultar API")
    else:
        print("RESULTADO: ")
        print(f"CEP: {dados[0]}")
        print(f"Logradouro: {dados[1]}")
        print(f"Bairro: {dados[2]}")
        print(f"Cidade: {dados[3]}")
        print(f"Estado: {dados[4]}")

def buscar_dados_banco(cep):
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="strong_password",
            port=3307,
            database="softex"
        )
        cursor = connection.cursor()
        cursor.execute(f"SELECT * FROM cep WHERE cep like {cep};")
        meu_cep = cursor.fetchone()
        return meu_cep
    except mysql.connector.Error as err:
        print(f"Erro ao conectar ou executar a consulta: {err}")
        return
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
        if 'connection' in locals() and connection.is_connected():
            connection.close()


def inserir_dados_banco(dados):
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="strong_password",
            port=3307,
            database="softex"
        )
        cursor = connection.cursor()
        cursor.execute(f"insert into cep (cep, logradouro, bairro, cidade, estado) values (\"{dados['cep'].replace("-","")}\", \"{dados['logradouro']}\", \"{dados['bairro']}\", \"{dados['localidade']}\", \"{dados['uf']}\")");
        connection.commit()
    except mysql.connector.Error as err:
        print(f"Erro ao conectar ou executar a consulta: {err}")
        return
    finally:
        if 'cursor' in locals() and cursor is not None:
            cursor.close()
        if 'connection' in locals() and connection.is_connected():
            connection.close()

cep_input = input("Qual o seu cep? ")
consultar_cep(cep_input)