from bs4 import BeautifulSoup

def get_uid(html):
    soup = BeautifulSoup(html, 'lxml')
    dic = {}
    for option in soup.find_all('option'):
        dic['id_universidade'] = option['value']
        dic['nome_universidade'] = option.text

    return dic

def get_pid(html):
    soup = BeautifulSoup(html, 'lxml')
    pigs = []
    soup = soup.find('select', {"onclick":"check('form:checkPrograma')"})
    for option in soup.find_all('option'):
        if option['value'] != '-1':
            dic = {}
            dic['id_programa'] = option['value']
            dic['nome_programa'] = option.text.split(' (')[0]
            dic['codigo_programa'] = option.text.split(' (')[1].split(')')[0]
            pigs.append(dic)
    return pigs
            