**Music Classifier**

Classificador de gênero musical baseado exclusivamente no texto da letra, utilizando técnicas de Machine Learning (LinearSVC).  
Este projeto foi desenvolvido com auxílio e materias que o professor Robson (Unisagrado) nos disponibilizou.


##  Sobre o Projeto

O objetivo é treinar e disponibilizar um classificador capaz de prever o gênero musical de uma música analisando apenas suas letras.

O pipeline inclui:

- Pré-processamento e limpeza de texto. 
- Vetorização com TF-IDF.
- Treinamento com LinearSVC.
- Exportação do pipeline treinado (`modelo_nb.joblib` e `vetorizador.joblib`). 
- Inferência: Local.


##  Estrutura do Repositório

- Pasta "models" == Contém a exportação do modelo treinado.
- Pasta "utils" == Contém todos os arquivos (processos) necessários para o desenvolvimento do modelo.
- Arquivo "comando_biblioteca_nltk == Contém os comandos para a instalação (se preciso) da biblioteca NLTK.
- Arquivo "main.py" == É o arquivo responsável por rodar o Classificador de Músicas (Programa Interativo).
- Arquivo "musicas.xlsx" == Dataset com centenas de músicas que ajudaram no treinamento do modelo. O Dataset foi disponibilizado
unicamente pelo Professor Robson.
- Arquivo "treinar_modelo" == É o arquivo responsável para 'rodar' os utils, treinando, criando e exportando o modelo. Como os arquivos
já estão gerados no "models" não é preciso rodar o mesmo. Porém, caso queira rodar, não ocorrerá erro algum.
- Arquivo "version" == Rodando esse arquivo é mostrado a versão de todos os "requirements" utilizados no projeto.

##  Reprodutibilidade

Este projeto garante:

- Código modular. 
- Pipeline exportado.  
- Scripts separados para cada etapa.   


##  Ética e Limitações

- O modelo é limitado pelo dataset.  
- Letras podem conter linguagem ofensiva.
- Não analisa melodia, ritmo ou voz — apenas texto.  
- Uso recomendado somente para fins acadêmicos.  


##  Autores – Grupo 05

- Carlos Eduardo Rodrigues Silva  
- Daniel Lucarelli Cerri 
- Murilo Moretto Marques 
- Melck Silva de Oliveira Nascimento


> Para qualquer dúvida ou atualização, entrar em contato com:

murilomoretto21@gmail.com

