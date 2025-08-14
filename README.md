

 <h1 align="center"> Gerenciador de Despesas no Terminal com Exportação para PDF
 </h1> 
  

Este projeto é um gerenciador simples de despesas em Python que permite ao usuário registrar, visualizar e exportar seus gastos.
Ele funciona diretamente no terminal e organiza os dados em formato de tabela usando a biblioteca tabulate.
Também oferece a opção de gerar um relatório em PDF formatado com a biblioteca FPDF.

 <h2 align="center"> Funcionalidades </h2>

🔹Adicionar despesas informando descrição, categoria e valor.

🔹Listar despesas no terminal em formato de tabela organizada.

🔹Cálculo automático do total de despesas cadastradas.

🔹Exportar relatório em PDF com cabeçalho e tabela formatada.

🔹Layout da tabela no terminal personalizável (ex.: grid, rounded_grid, fancy_grid, etc.).

<h2 align="center"> Bibliotecas utilizadas </h2> 

tabulate → para exibir dados organizados no terminal.

fpdf → para gerar relatórios PDF.

<h2 align="center"> Como funciona </h2> 

Cadastro das despesas: O usuário informa descrição, categoria e valor, que são armazenados em uma lista.

Listagem no terminal: A função listar_despesas monta a tabela com numeração automática, soma total e exibição formatada no terminal.

Exportação para PDF: Ao chamar exportar_pdf, o programa reutiliza os dados da listagem (return_data=True) para gerar o relatório em PDF com cabeçalho e linhas de tabela.

Personalização: O formato da tabela no terminal é definido no parâmetro tablefmt, podendo ser alterado facilmente.

Obs: Para melhor observação, recomendo instalar a extensão: "vscode-pdf". 



<img width="1032" height="762" alt="imgg" src="https://github.com/user-attachments/assets/bcf79836-55b8-4611-bead-95acdaeb8ecb" />
