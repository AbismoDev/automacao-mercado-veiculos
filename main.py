from database import iniciar_banco, salvar_veiculos, filtrar_oportunidades
from scraper import obter_conteudo_html
from exportador import exportar_para_csv

def main ():
    print("[+] Iniciando rotina de monitoramento de mercado...")
    banco = iniciar_banco()
    if banco:
        print("[+] Banco de dados inicializado com sucesso.")

    print("[+] Coletando anúncios de veículos...")
    lista_veiculos = obter_conteudo_html()
    if lista_veiculos is not None:
        salva_banco = salvar_veiculos(lista_veiculos)
        if salva_banco:
            print(f"[+] {len(lista_veiculos)} veículos processados e persistidos no SQLite.")

    entrada_usuario = input("\n[?] Deseja filtrar veículos até quantos KM? [Padrão: 40000 / 'todos']: ").strip()
    km_filtro = None
    if entrada_usuario.lower() in ["todos", "t", "0"]:        
        print("[*] Gerando relatório com TODO o estoque capturado...")
    elif entrada_usuario.isdigit():
        km_filtro = int(entrada_usuario)
        print(f"[*] Filtrando oportunidades com até {km_filtro:,} km...")
    else:
        km_filtro = 40000
        print("[*] Entrada padrão aplicada: oportunidades com até 40.000 km...")

    busca_filtrada = filtrar_oportunidades(km_filtro)
    print(f"[+] {len(busca_filtrada)} oportunidades encontradas.")

    if len(busca_filtrada) > 0:
        exportar_relatorio = exportar_para_csv(busca_filtrada)
        if exportar_relatorio[0]:
            print(f"[+] Relatório gerado com sucesso em {exportar_relatorio[1]}.")
            print("[+] Rotina concluída com sucesso.")

if __name__ == "__main__":
    main()