from tabulate import tabulate
from fpdf import FPDF

class Despesa:
    def __init__(self, descricao, categoria, valor):
        self.descricao = descricao
        self.categoria = categoria
        self.valor = valor


class ControleDespesas:
    def __init__(self): 
        self.despesas = [] #  <-   é uma lista onde guardamos todas as despesas cadastradas.
    
    def adicionar_despesas(self, despesa):  #  Recebe um objeto Despesa e guarda dentro da lista despesas.
        self.despesas.append(despesa)
    
    def listar_despesas(self, return_data=False):
# O parâmetro return_data é opcional e por padrão vale False.
# Ele serve como chave de controle para dizer ao método se ele:
# Vai imprimir a tabela na tela (return_data=False).
# Vai apenas retornar os dados como lista (return_data=True), sem imprimir nada.
        if self.despesas:
            tabela = []
            total = 0
            for index, despesa in enumerate(self.despesas, start=1): # numerar automaticamente as linhas da tabela.
                tabela.append([index, despesa.descricao, despesa.categoria, f"R$ {despesa.valor:.2f}"])
                total += despesa.valor 
            tabela.append(["", "", "TOTAL", f"R$ {total:.2f}"])

            if return_data:   # Se return_data=True, o método não imprime nada — apenas devolve (return) a variável tabela para quem chamou.
                return tabela # Se return_data=False (padrão), o método imprime a tabela com tabulate.
            else:
                print(tabulate(tabela, headers=["Nº", "Descrição", "Categoria", "Valor"], tablefmt="rounded_grid"))
        else:
            print("Nenhuma despesa foi cadastrada")
            return [] if return_data else None

    def exportar_pdf(self, nome_arquivo="despesas.pdf"): # “Chame listar_despesas(), mas não imprima no terminal,
        dados = self.listar_despesas(return_data=True) #    apenas me dê a lista de dados para eu usar aqui no PDF.”
        if not dados:
            print("⚠️ Não há despesas para exportar.")
            return
        
        pdf = FPDF() # Cria um objeto da classe FPDF, funciona como um arquivo vazio
        pdf.add_page() # Adiciona uma nova página no PDF. Por padrão é tamanho A4
        pdf.set_font("Arial", size=12) # Define a fonte e o tamanho da letra
        pdf.cell(200, 10, "Relatório de Despesas", ln=True, align="C")
#       200mm Largura x 10mm Altura | txt in celula | after writing, jump to the next line. | Centers the text
        pdf.ln(10)

        linha = ["Nº", "Descrição", "Categoria", "Valor"]
        pdf.set_font("Arial", size=10)
        pdf.cell(10, 8, str(linha[0]), border=1)  # Coluna Nº
        pdf.cell(60, 8, str(linha[1]), border=1)  # Coluna Descrição
        pdf.cell(60, 8, str(linha[2]), border=1)  # Coluna Categoria
        pdf.cell(30, 8, str(linha[3]), border=1)  # Coluna Valor
        pdf.ln()  # Pula para a próxima linha no PDF


        for linha in dados:
            pdf.cell(10, 8, str(linha[0]), border=1)
            pdf.cell(60, 8, str(linha[1]), border=1)
            pdf.cell(60, 8, str(linha[2]), border=1)
            pdf.cell(30, 8, str(linha[3]), border=1)
            pdf.ln()
        
        pdf.output(nome_arquivo)
        print(f"📄 PDF gerado: {nome_arquivo}")


if __name__ == '__main__':    
    controle = ControleDespesas()

    while True:
        print("\n1. Adicionar Despesas.")
        print("2. Listar despesas.")
        print("3. Sair")
        print("4. Exportar despesas para PDF.")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            descricao = input('Qual a descrição do produto? ')
            categoria = input('Qual a categoria do produto? ')
            try:
                valor = float(input('Qual o valor do produto? R$ '))
            except ValueError:
                print("⚠️ Valor inválido! Digite um número.")
                continue
            
            despesa = Despesa(descricao, categoria, valor)
            controle.adicionar_despesas(despesa)

            print("✅ Despesa adicionada com sucesso!")

        elif opcao == '2':
            controle.listar_despesas()

        elif opcao == '3':
            print("🚪 Saindo...")
            break

        elif opcao == '4':
            controle.exportar_pdf()

        else:
            print("❌ Opção inválida, tente novamente.")
