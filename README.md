📊 Projeto ETL com Python – Times de Futebol
📌 Descrição

Este projeto tem como objetivo demonstrar um fluxo ETL (Extração, Transformação e Carregamento) utilizando Python e Pandas, aplicando conceitos básicos de Ciência de Dados em um cenário prático.

Os dados utilizados representam informações de times de futebol brasileiros, como nome, estado e cidade.

🔄 Fluxo ETL

🔹 Extração

Os dados são extraídos a partir de um arquivo CSV (times.csv) contendo informações dos times.

🔹 Transformação

Durante a transformação, é criada uma nova coluna com mensagens personalizadas, combinando os dados de cada time em um texto informativo.

🔹 Carregamento

Os dados transformados são salvos em um novo arquivo CSV (mensagens_times.csv), contendo tanto os dados originais quanto as mensagens geradas.

🛠 Tecnologias Utilizadas

• Python

• Pandas

• CSV



📂 Estrutura do Projeto
etl-python-times
 ┣ 📄 times.csv
 
 ┣ 📄 main.py
 
 ┣ 📄 mensagens_times.csv
 
 ┗ 📄 README.md




▶️ Como Executar o Projeto

Clone o repositório:

git clone https://github.com/Jhonatanlima03/Explorando-IA-Generativa-em-um-Pipeline-de-ETL-com-Python/new/main


🔹Instale a dependência necessária:

🔹pip install pandas


Execute o script principal:

🔹python main.py

📄 Exemplo de Entrada (times.csv)
nome,estado,cidade
Cruzeiro,MG,Belo Horizonte
Flamengo,RJ,Rio de Janeiro
São Paulo,SP,São Paulo
Internacional,RS,Porto Alegre
Palmeiras,SP,São Paulo
Santos,SP,Santos

📄 Exemplo de Saída (mensagens_times.csv)
nome,estado,cidade,mensagem
Cruzeiro,MG,Belo Horizonte,"O time Cruzeiro é do estado de MG, com sede na cidade de Belo Horizonte."
Flamengo,RJ,Rio de Janeiro,"O time Flamengo é do estado de RJ, com sede na cidade de Rio de Janeiro."
São Paulo,SP,São Paulo,"O time São Paulo é do estado de SP, com sede na cidade de São Paulo."
Internacional,RS,Porto Alegre,"O time Internacional é do estado de RS, com sede na cidade de Porto Alegre."
Palmeiras,SP,São Paulo,"O time Palmeiras é do estado de SP, com sede na cidade de São Paulo."
Santos,SP,Santos,"O time Santos é do estado de SP, com sede na cidade de Santos."

🚀 Aprendizados

• Compreensão do fluxo ETL

• Leitura e escrita de arquivos CSV com Pandas

• Criação de funções para transformação de dados

• Manipulação de DataFrames

📌 Observação

Durante a visualização no console, o Pandas pode truncar textos longos com ..., porém os dados completos são corretamente armazenados no arquivo de saída.

📈 Próximos Passos (Melhorias Futuras)

• Tratamento de dados nulos

• Padronização de textos

• Inclusão de novas colunas derivadas

• Integração com banco de dados ou API
