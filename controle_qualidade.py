class Peca:
    """Representa uma peça da linha de produção"""
    def __init__(self, id, peso, cor, comprimento):
        self.id = id
        self.peso = peso
        self.cor = cor.lower()
        self.comprimento = comprimento
        self.aprovada = False
        self.motivos_reprovacao = []
    
    def validar(self):
        """Valida a peça conforme os critérios de qualidade"""
        self.motivos_reprovacao = []
        
        # Validar peso (95g - 105g)
        if self.peso < 95 or self.peso > 105:
            self.motivos_reprovacao.append(f"Peso fora do padrão: {self.peso}g (esperado: 95-105g)")
        
        # Validar cor (azul ou verde)
        if self.cor not in ['azul', 'verde']:
            self.motivos_reprovacao.append(f"Cor inválida: {self.cor} (esperado: azul ou verde)")
        
        # Validar comprimento (10cm - 20cm)
        if self.comprimento < 10 or self.comprimento > 20:
            self.motivos_reprovacao.append(f"Comprimento fora do padrão: {self.comprimento}cm (esperado: 10-20cm)")
        
        # Peça aprovada se não houver motivos de reprovação
        self.aprovada = len(self.motivos_reprovacao) == 0
        return self.aprovada
    
    def __str__(self):
        status = "APROVADA" if self.aprovada else "REPROVADA"
        return f"ID: {self.id} | Peso: {self.peso}g | Cor: {self.cor} | Comprimento: {self.comprimento}cm | Status: {status}"


class Caixa:
    """Representa uma caixa de armazenamento de peças aprovadas"""
    def __init__(self, numero):
        self.numero = numero
        self.pecas = []
        self.capacidade_maxima = 10
        self.fechada = False
    
    def adicionar_peca(self, peca):
        """Adiciona uma peça aprovada na caixa"""
        if self.fechada:
            return False
        
        if len(self.pecas) < self.capacidade_maxima:
            self.pecas.append(peca)
            if len(self.pecas) == self.capacidade_maxima:
                self.fechada = True
            return True
        return False
    
    def esta_cheia(self):
        """Verifica se a caixa atingiu capacidade máxima"""
        return len(self.pecas) >= self.capacidade_maxima
    
    def __str__(self):
        status = "FECHADA" if self.fechada else "EM PREENCHIMENTO"
        pecas_ids = ", ".join([p.id for p in self.pecas])
        return f"Caixa #{self.numero} - {status} ({len(self.pecas)}/10 peças): {pecas_ids}"


class SistemaControleQualidade:
    """Sistema principal de controle de qualidade e produção"""
    def __init__(self):
        self.pecas_inspecionadas = []
        self.caixas_fechadas = []
        self.caixa_atual = None
        self.numero_caixa = 1
    
    def inspecionar_peca(self, id, peso, cor, comprimento):
        """Inspeciona uma peça e a processa conforme resultado"""
        peca = Peca(id, peso, cor, comprimento)
        peca.validar()
        self.pecas_inspecionadas.append(peca)
        
        print(f"\n{'='*60}")
        print(f"INSPEÇÃO DA PEÇA: {peca.id}")
        print(f"{'='*60}")
        
        if peca.aprovada:
            print(f"✓ PEÇA APROVADA")
            print(f"  Peso: {peca.peso}g | Cor: {peca.cor} | Comprimento: {peca.comprimento}cm")
            self._armazenar_peca(peca)
        else:
            print(f"✗ PEÇA REPROVADA")
            print(f"  Peso: {peca.peso}g | Cor: {peca.cor} | Comprimento: {peca.comprimento}cm")
            print(f"\n  Motivos da reprovação:")
            for motivo in peca.motivos_reprovacao:
                print(f"    • {motivo}")
        
        return peca.aprovada
    
    def _armazenar_peca(self, peca):
        """Armazena peça aprovada em caixas"""
        # Criar nova caixa se necessário
        if self.caixa_atual is None or self.caixa_atual.esta_cheia():
            if self.caixa_atual and self.caixa_atual.esta_cheia():
                self.caixas_fechadas.append(self.caixa_atual)
                print(f"\n  ✓ Caixa #{self.caixa_atual.numero} FECHADA (10/10 peças)")
                self.numero_caixa += 1
            
            self.caixa_atual = Caixa(self.numero_caixa)
            print(f"\n  → Nova caixa #{self.numero_caixa} iniciada")
        
        self.caixa_atual.adicionar_peca(peca)
        print(f"  → Peça adicionada à Caixa #{self.caixa_atual.numero} ({len(self.caixa_atual.pecas)}/10)")
    
    def gerar_relatorio(self):
        """Gera relatório consolidado do sistema"""
        pecas_aprovadas = [p for p in self.pecas_inspecionadas if p.aprovada]
        pecas_reprovadas = [p for p in self.pecas_inspecionadas if not p.aprovada]
        
        print(f"\n{'='*60}")
        print(f"RELATÓRIO CONSOLIDADO DE PRODUÇÃO")
        print(f"{'='*60}\n")
        
        # Resumo geral
        print("📊 RESUMO GERAL")
        print(f"{'─'*60}")
        print(f"Total de peças inspecionadas: {len(self.pecas_inspecionadas)}")
        print(f"Peças aprovadas: {len(pecas_aprovadas)}")
        print(f"Peças reprovadas: {len(pecas_reprovadas)}")
        print(f"Taxa de aprovação: {(len(pecas_aprovadas)/len(self.pecas_inspecionadas)*100):.1f}%")
        print(f"Caixas fechadas: {len(self.caixas_fechadas)}")
        if self.caixa_atual and len(self.caixa_atual.pecas) > 0:
            print(f"Caixa em preenchimento: 1 ({len(self.caixa_atual.pecas)}/10)")
        
        # Detalhamento das reprovações
        if pecas_reprovadas:
            print(f"\n❌ DETALHAMENTO DAS REPROVAÇÕES")
            print(f"{'─'*60}")
            for peca in pecas_reprovadas:
                print(f"\nPeça: {peca.id}")
                print(f"  Especificações: Peso={peca.peso}g | Cor={peca.cor} | Comprimento={peca.comprimento}cm")
                print(f"  Motivos:")
                for motivo in peca.motivos_reprovacao:
                    print(f"    • {motivo}")
        
        # Status das caixas
        print(f"\n📦 STATUS DAS CAIXAS")
        print(f"{'─'*60}")
        for caixa in self.caixas_fechadas:
            print(caixa)
        
        if self.caixa_atual and len(self.caixa_atual.pecas) > 0:
            print(self.caixa_atual)
        
        print(f"\n{'='*60}\n")


def menu_principal():
    """Interface de menu do sistema"""
    sistema = SistemaControleQualidade()
    
    print("="*60)
    print("SISTEMA DE CONTROLE DE QUALIDADE INDUSTRIAL")
    print("="*60)
    
    while True:
        print("\n\nMENU PRINCIPAL:")
        print("1. Inspecionar nova peça")
        print("2. Inspecionar múltiplas peças")
        print("3. Gerar relatório consolidado")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == "1":
            print("\n--- CADASTRO DE PEÇA ---")
            try:
                id_peca = input("ID da peça: ").strip()
                peso = float(input("Peso (g): "))
                cor = input("Cor: ").strip()
                comprimento = float(input("Comprimento (cm): "))
                
                sistema.inspecionar_peca(id_peca, peso, cor, comprimento)
            except ValueError:
                print("\n✗ Erro: Valores numéricos inválidos!")
            except Exception as e:
                print(f"\n✗ Erro: {e}")
        
        elif opcao == "2":
            print("\n--- CADASTRO EM LOTE ---")
            try:
                qtd = int(input("Quantas peças deseja cadastrar? "))
                for i in range(qtd):
                    print(f"\n→ Peça {i+1}/{qtd}")
                    id_peca = input("  ID: ").strip()
                    peso = float(input("  Peso (g): "))
                    cor = input("  Cor: ").strip()
                    comprimento = float(input("  Comprimento (cm): "))
                    sistema.inspecionar_peca(id_peca, peso, cor, comprimento)
            except ValueError:
                print("\n✗ Erro: Valores inválidos!")
            except Exception as e:
                print(f"\n✗ Erro: {e}")
        
        elif opcao == "3":
            if len(sistema.pecas_inspecionadas) == 0:
                print("\n✗ Nenhuma peça foi inspecionada ainda!")
            else:
                sistema.gerar_relatorio()
        
        elif opcao == "4":
            print("\n👋 Encerrando sistema... Até logo!")
            break
        
        else:
            print("\n✗ Opção inválida! Tente novamente.")


# Função de teste/demonstração
def executar_teste():
    """Executa um teste automatizado do sistema"""
    print("EXECUTANDO TESTE AUTOMATIZADO DO SISTEMA\n")
    
    sistema = SistemaControleQualidade()
    
    # Peças de teste
    pecas_teste = [
        ("PEC-001", 100, "azul", 15),      # Aprovada
        ("PEC-002", 98, "verde", 18),      # Aprovada
        ("PEC-003", 110, "azul", 15),      # Reprovada - peso
        ("PEC-004", 100, "vermelho", 15),  # Reprovada - cor
        ("PEC-005", 100, "azul", 25),      # Reprovada - comprimento
        ("PEC-006", 102, "verde", 12),     # Aprovada
        ("PEC-007", 99, "azul", 16),       # Aprovada
        ("PEC-008", 103, "verde", 14),     # Aprovada
        ("PEC-009", 97, "azul", 19),       # Aprovada
        ("PEC-010", 101, "verde", 11),     # Aprovada
        ("PEC-011", 104, "azul", 13),      # Aprovada
        ("PEC-012", 96, "verde", 17),      # Aprovada
        ("PEC-013", 105, "azul", 20),      # Aprovada
        ("PEC-014", 100, "verde", 10),     # Aprovada
    ]
    
    for peca in pecas_teste:
        sistema.inspecionar_peca(*peca)
    
    sistema.gerar_relatorio()


# Ponto de entrada do programa
if __name__ == "__main__":
    print("\nEscolha o modo de execução:")
    print("1. Menu interativo")
    print("2. Teste automatizado")
    
    modo = input("\nOpção: ").strip()
    
    if modo == "1":
        menu_principal()
    elif modo == "2":
        executar_teste()
    else:
        print("Opção inválida! Executando menu interativo...")
        menu_principal()