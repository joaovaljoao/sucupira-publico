import pandas as pd
import os
from scraping import get_uid, get_pid


# definir a pasta de origem dos arquivos CSV
folder = 'output/PlanilhaDocentes/2020/'

# listar todos os arquivos CSV na pasta de origem e que tamanho sejam maiores que 8kb
arquivos_csv = [arquivo for arquivo in os.listdir(folder) if arquivo.endswith('.csv') and os.path.getsize(os.path.join(folder, arquivo)) > 8000]
print(f'Foram encontrados {len(arquivos_csv)} arquivos CSV na pasta de origem')

# concatenar todos os arquivos CSV em um único dataframe lendo e escrevendo um por u para evitar problemas de memória

for arquivo in arquivos_csv:
    print(f'Lendo arquivo {arquivo}...')
    df = pd.read_csv(os.path.join(folder, arquivo), sep='\t', encoding='latin-1', low_memory=False)




    producao_indice = []

    # Inicializar a variável "indice" com 0
    indice = 0

    # Iterar sobre as linhas do dataframe
    for i, row in df.iterrows():

        # Se a coluna "Ordem" for igual a 1.0, incrementar o índice da produção
        if 'Ordem'in row.keys() and row["Ordem"] == 1.0:
            indice += 1

        # Adicionar o índice da produção à lista
        producao_indice.append(indice)

    # Adicionar a lista como uma nova coluna no dataframe
    df["Indice"] = producao_indice

    # selecionando as colunas desejadas para a tabela de autores
    df_autores = df[['Indice', 'Ordem', 'Autor', 'Categoria']].dropna(subset=['Autor'])
    # df_autores.to_csv('autores.csv', sep=';', index=False, mode='a', header= not os.path.exists('autores.csv'))

    # selecionando as colunas desejadas para a tabela de produções
    df_producoes = df.drop(columns=['Autor', 'Categoria', 'Ordem']).dropna(subset=['Nome do Detalhamento'])

    tipos_producao = df_producoes["Subtipo"].unique()
    df_producoes_list = []

    for tipo in tipos_producao:
        df_tipo = df_producoes[df_producoes["Subtipo"] == tipo].copy()

        # remover index duplicado
        
        df_tipo = df_tipo.reset_index(drop=True)
        df_tipo.drop_duplicates(subset=["Indice", "Nome do Detalhamento"], inplace=True)
        df_tipo.fillna(method='ffill', inplace=True)

        df_tipo_pivot = df_tipo.pivot(index="Indice", columns="Nome do Detalhamento", values="Valor do Detalhamento")
        df_tipo_final = pd.merge(df_tipo[["Sigla da IES", "Instituição de Ensino", "Código do Programa", "Programa",
                                        "Ano da Publicação", "Título", "Produção Glosada?", "Tipo de Produção",
                                        "Subtipo", "A Produção é vinculada a Trabalho de Conclusão?",
                                        "Indice", "Área de Concentração", "Linha de Pesquisa", "Projeto de Pesquisa"]].drop_duplicates(subset=["Indice"]),
                                df_tipo_pivot, on="Indice")
        df_producoes_list.append(df_tipo_final)
        pasta = 'output/PlanilhaDocentes/2020/'
        codigo_programa = df_tipo_final['Código do Programa'].unique()[0]
        filename = f"{tipo.lower().replace(' ', '_')}.csv"
        df_tipo_final.drop_duplicates().to_csv(filename, sep=';', index=False, mode='a', header=not os.path.exists(filename),  encoding='latin-1', quoting=1, quotechar='"', escapechar='\\')

