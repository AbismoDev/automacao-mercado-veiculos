import os
import csv

def exportar_para_csv (dados, nome_arquivo="oportunidades_compra.csv"):
    caminho_pasta = os.path.join("data", "relatorios")
    caminho_arquivo = os.path.join(caminho_pasta, nome_arquivo)
    os.makedirs(caminho_pasta, exist_ok=True)

    with open(caminho_arquivo, mode="w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["Modelo", "Preço (R$)", "Quilometragem (KM)"])
        escritor.writerows(dados)
        return [True, caminho_arquivo]