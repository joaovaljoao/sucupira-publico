from sucupira_requests import Sucupira
from scraping import get_uid, get_pid
import pandas as pd
import os


# ignore warnings
import warnings
warnings.filterwarnings("ignore")


programas_df = pd.read_csv('br-capes-colsucup-prog-2020-2021-11-10.csv', encoding='latin-1', sep=';')
codigo_programa = programas_df['CD_ENTIDADE_CAPES'].unique().tolist()
print(f'Foram encontrados {len(codigo_programa)} ies diferentes')

df_dados_programas = pd.DataFrame(columns=['id_programa', 'nome_programa', 'codigo_programa', 'uid', 'nome_universidade'])
df_dados_programas.to_csv('dados_programas.csv', index=False, sep=';')

for codigo in codigo_programa:
    print(f'Buscando universidade com código {codigo}...')

    sucupira = Sucupira('2020', codigo)

    uid = get_uid(sucupira.post().text)
    id_universidade = uid['id_universidade']
    pid = get_pid(sucupira.post_uid(id_universidade).text)



    # adiciona o uid no dicionário
    for program_info in pid:
        program_info['uid'] = uid['id_universidade']
        program_info['nome_universidade'] = uid['nome_universidade']
        
        dados = pd.DataFrame(program_info, index=[0])
        dados.to_csv('dados_programas.csv', mode='a', index=False, header=False, sep=';')
        print(f'Universidade {uid["nome_universidade"]} encontrada com sucesso!')
        # checa se o programa já foi baixado
        codigo_programa = program_info["codigo_programa"].replace('/', '_')
        filename = f'output/dados_programas/{sucupira.year}/{codigo_programa}.csv'
        if os.path.exists(filename):
            print(f'Programa {program_info["nome_programa"]} da universidade {program_info["nome_universidade"]} já foi baixado!')
            continue
        sucupira.download_csv(uid['id_universidade'], program_info['nome_programa'].split('/')[0], program_info['id_programa'], codigo_programa)
        print(f'Programa {program_info["nome_programa"]} da universidade {program_info["nome_universidade"]} baixado com sucesso!')
        # sleep randomico para evitar bloqueio entre 1 e 1.5 segundos

print('fim')