import csv

class OrcamentoAluguel:
    def __init__(self, tipo_imovel, quartos=1, vagas_garagem=0, possui_criancas=True, parcelas_contrato=1):
        self.tipo_imovel = tipo_imovel.lower()
        self.quartos = quartos
        self.vagas_garagem = vagas_garagem
        self.possui_criancas = possui_criancas
        self.parcelas_contrato = max(1, min(parcelas_contrato, 5)) # Limita entre 1 e 5
        
        # Constantes de Valores
        self.VALOR_CONTRATO_TOTAL = 2000.00
        
    def calcular_aluguel_base(self):
        """Calcula o valor do aluguel mensal com base no tipo e adicionais."""
        valor_mensal = 0.0
        
        # 1. Definição do valor padrão
        if self.tipo_imovel == 'apartamento':
            valor_mensal = 700.00
            # Adicional de quartos
            if self.quartos == 2:
                valor_mensal += 200.00
            # Adicional de garagem
            if self.vagas_garagem > 0:
                valor_mensal += 300.00
            # Desconto para quem não tem crianças (5%)
            if not self.possui_criancas:
                valor_mensal *= 0.95
                
        elif self.tipo_imovel == 'casa':
            valor_mensal = 900.00
            if self.quartos == 2:
                valor_mensal += 250.00
            if self.vagas_garagem > 0:
                valor_mensal += 300.00
                
        elif self.tipo_imovel == 'estudio':
            valor_mensal = 1200.00
            # Regra de vagas para estúdio
            if self.vagas_garagem == 2:
                valor_mensal += 250.00
            elif self.vagas_garagem > 2:
                vagas_extras = self.vagas_garagem - 2
                valor_mensal += 250.00 + (vagas_extras * 60.00)
                
        return valor_mensal

    def calcular_parcela_contrato(self):
        """Calcula o valor da parcela mensal da taxa de contrato imobiliário."""
        return self.VALOR_CONTRATO_TOTAL / self.parcelas_contrato

    def gerar_csv_12_meses(self, nome_arquivo="orcamento_12_meses.csv"):
        """Gera um arquivo .csv detalhando a cobrança dos próximos 12 meses."""
        aluguel_mensal = self.calcular_aluguel_base()
        parcela_contrato_total = self.calcular_parcela_contrato()
        
        with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
            escritor = csv.writer(arquivo, delimiter=';')
            # Cabeçalho
            escritor.writerow(['Mês', 'Valor Aluguel (R$)', 'Parcela Contrato (R$)', 'Total Mensal (R$)'])
            
            for mes in range(1, 13):
                # A taxa de contrato só é cobrada até o limite de parcelas escolhido pelo cliente (máx 5)
                vencimento_contrato = parcela_contrato_total if mes <= self.parcelas_contrato else 0.0
                total_mes = aluguel_mensal + vencimento_contrato
                
                escritor.writerow([
                    f"Mês {mes}",
                    f"{aluguel_mensal:.2f}",
                    f"{vencimento_contrato:.2f}",
                    f"{total_mes:.2f}"
                ])
        print(f"\n[Sucesso] Arquivo '{nome_arquivo}' gerado com as 12 parcelas do orçamento!")


# --- Fluxo de Execução Externa (Interface do Usuário) ---
if __name__ == "__main__":
    print("="*50)
    print("       SISTEMA DE ORÇAMENTOS - IMOBILIÁRIA R.M       ")
    print("="*50)
    
    # Coleta de dados do Imóvel
    print("\nTipos disponíveis: 1 - Apartamento | 2 - Casa | 3 - Estudio")
    opcao = input("Escolha o tipo de imóvel (1/2/3): ").strip()
    
    mapa_imoveis = {"1": "apartamento", "2": "casa", "3": "estudio"}
    tipo = mapa_imoveis.get(opcao, "apartamento")
    
    quartos = 1
    if tipo in ["apartamento", "casa"]:
        quartos = int(input("Quantidade de quartos (1 ou 2): ") or 1)
        
    vagas = int(input("Quantidade de vagas de garagem/estacionamento: ") or 0)
    
    criancas = True
    if tipo == "apartamento":
        resp = input("Possui crianças residindo? (S/N): ").strip().upper()
        criancas = False if resp == 'N' else True

    # Coleta de dados do Contrato
    print("\nA taxa de contrato padrão é de R$ 2.000,00")
    parcelas = int(input("Deseja parcelar a taxa de contrato em quantas vezes? (1 a 5): ") or 1)
    
    # Instanciando o Objeto da classe
    orcamento = OrcamentoAluguel(
        tipo_imovel=tipo, 
        quartos=quartos, 
        vagas_garagem=vagas, 
        possui_criancas=criancas, 
        parcelas_contrato=parcelas
    )
    
    # Exibição dos Resultados na tela
    aluguel_final = orcamento.calcular_aluguel_base()
    parc_contrato = orcamento.calcular_parcela_contrato()
    
    print("\n" + "="*40)
    print("         RESUMO DO ORÇAMENTO")
    print("="*40)
    print(f"Tipo do Imóvel:         {tipo.capitalize()}")
    print(f"Quartos:                {quartos}")
    print(f"Vagas de Garagem:       {vagas}")
    print(f"Valor Mensal Aluguel:   R$ {aluguel_final:.2f}")
    print(f"Taxa de Contrato:       R$ 2.000,00 (em {orcamento.parcelas_contrato}x de R$ {parc_contrato:.2f})")
    print("-"*40)
    print(f"Nos primeiros {orcamento.parcelas_contrato} meses você pagará: R$ {(aluguel_final + parc_contrato):.2f}/mês")
    print(f"Nos meses seguintes você pagará:       R$ {aluguel_final:.2f}/mês")
    print("="*40)
    
    # Exportação para CSV
    exportar = input("\nDeseja gerar o arquivo .CSV com a projeção de 12 meses? (S/N): ").strip().upper()
    if exportar == 'S':
        orcamento.gerar_csv_12_meses()
