import requests
import os
from bs4 import BeautifulSoup

def salva_html_local (res, nome_arquivo):
    pasta_destino = os.path.join("data", "cache")
    os.makedirs(pasta_destino, exist_ok=True)

    local_salvamento = os.path.join(pasta_destino, nome_arquivo)

    with open(local_salvamento, mode="w", newline="", encoding="utf-8") as arquivo:
        arquivo.write(res)

def ler_html_local (nome_arquivo):
    pasta_destino = os.path.join("data", "cache")
    arquivo_destino = os.path.join(pasta_destino, nome_arquivo)
    conteudo = None

    with open(arquivo_destino, mode="r", newline="", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()

    return conteudo

def extrair_dado (item, tag, classe, tipo):
    dado_extraido = None

    if tipo == "km":
        dado_extraido = item.find_all(tag, classe)
        dado = dado_extraido[1].get_text(strip=True) if dado_extraido else ""        
    else:
        dado_extraido = item.find(tag, classe)
        dado = dado_extraido.get_text(strip=True) if dado_extraido else ""
        

    return dado 

def requisitar_pagina (url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7"
    }

    try:
        resposta = requests.get(url, headers=headers, timeout=10)
        resposta.raise_for_status()

        return resposta.text
    except requests.exceptions.HTTPError as erro_http:
        print(f"[!] Erro HTTP no servidor: {erro_http}")
        return None
    except requests.exceptions.ConnectionError:
        print("[!] Falha de conexão: Verifique sua internet ou o link informado.")
        return None
    except requests.exceptions.Timeout:
        print("[!] Tempo limite esgotado: O servidor demorou muito para responder.")
        return None
    except requests.exceptions.RequestException as erro_geral:
        print(f"[!] Falha inesperada na requisição: {erro_geral}")
        return None


def obter_conteudo_html ():
    conteudo_html = requisitar_pagina("https://lista.mercadolivre.com.br/veiculos-em-minas-gerais/")
    nome_arquivo = "dados_offline.html"

    if conteudo_html is None:
        print("[!] Falha na coleta web online. Carregando dados da base local de contingência...")
        conteudo_html = ler_html_local(nome_arquivo)

    soup = BeautifulSoup(conteudo_html, "html.parser")
    cards = soup.find_all("div", class_="poly-card__content")

    if not cards:
        print("[!] Bloqueio detectado ou sem anúncios. Ativando cache de contingência...")
        conteudo_html = ler_html_local(nome_arquivo)
        soup = BeautifulSoup(conteudo_html, "html.parser")
        cards = soup.find_all("div", class_="poly-card__content")

    veiculos_validados = []

    for item in cards:
        try:
            modelo = extrair_dado(item, "a", "poly-component__title", "")

            preco_extraido = extrair_dado(item, "span", "andes-money-amount__fraction", "")
            preco_limpo = preco_extraido.replace(".", "").strip()
            preco = float(preco_limpo)
    
            km_extraido = extrair_dado(item, "li", "poly-attributes_list__item poly-attributes_list__separator", "km")          
            km_limpo = km_extraido.replace("|", "").replace(".", "").replace("Km", "").strip()
            km = int(km_limpo)
    
            veiculos_validados.append([modelo, preco, km])
        except (ValueError, TypeError, AttributeError, IndexError) as e:
            print(f"Falha no veículo '{modelo}': {type(e).__name__} -> {e}")
            continue

    if len(veiculos_validados) > 0:
        salva_html_local(conteudo_html, nome_arquivo)

    return veiculos_validados