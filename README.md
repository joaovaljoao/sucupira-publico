# Coleta de dados da CAPES/Sucupira e indicadores de periódicos

Scripts em Python para coletar e organizar dados de pós-graduação e de periódicos científicos usados em
estudos de cientometria.

## O que tem aqui

- `src/sucupira_requests.py`: classe `Sucupira`, que consulta o portal público da Plataforma Sucupira
  (CAPES) com `requests` e `BeautifulSoup`, tratando a sessão e o `ViewState` do JSF, e baixa os dados dos
  programas de pós-graduação de cada instituição.
- `src/main.py`: lê o CSV de dados abertos da CAPES (`br-capes-colsucup-prog`), percorre as instituições pelo
  código `CD_ENTIDADE_CAPES` e salva os programas encontrados em CSV.
- `src/scraping.py`: funções de extração (IDs de universidades e programas) a partir do HTML.
- `src/teste.py` e `transforma_producao.ipynb`: transformam as planilhas de produção intelectual em tabelas
  de autores e de produções por subtipo (formato longo para largo, com `pandas`).
- `cite_score.ipynb`: obtém o CiteScore (Scopus) por periódico, a partir do Sourcerecord ID e do código de
  área ASJC da lista de fontes do Scopus.
- `wos.ipynb`: coleta paginada da lista de periódicos do Journal Citation Reports (Web of Science) por ano,
  gravando CSV.

## Como usar

```bash
pip install -r requirements.txt
cd src && python main.py
```

O arquivo `br-capes-colsucup-prog-2020-2021-11-10.csv` deve ser baixado do Portal de Dados Abertos da CAPES.
Os notebooks do Scopus e do JCR exigem acesso institucional: preencha `cookies` e `headers` com os da sua
própria sessão e não os versione.

Esta é uma versão pública e limpa do repositório original: sem credenciais de sessão, sem saídas de
execução e sem arquivos de dados.
