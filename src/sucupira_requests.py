import requests
from bs4 import BeautifulSoup as SOUP
from os import path, makedirs
from functools import cache
from time import sleep
import random

class Sucupira:
    def __init__(self, year, search_term):
        self.url = 'https://sucupira.capes.gov.br/sucupira/public/consultas/coleta/envioColeta/dadosFotoEnvioColeta.xhtml'
        self.session = requests.Session()
        self.response = self.session.get(self.url)
        self.cookies = {'JSESSIONID': self.response.cookies['JSESSIONID']}
        self.soup = SOUP(self.response.text, features='lxml')
        self.viewstate = self.soup.find('input', {'name': 'javax.faces.ViewState'})['value']
        self.year_id = calendar_id(self.soup)[year]
        self.search_term = search_term
        self.year = year

    def headers(self):
        headers = {
            'Accept': '*/*',
            'Accept-Language': 'pt-BR,pt;q=0.9',
            'Connection': 'keep-alive',
            'Content-type': 'application/x-www-form-urlencoded;charset=UTF-8',
            'DNT': '1',
            'Faces-Request': 'partial/ajax',
            'Origin': 'https://sucupira.capes.gov.br',
            'Referer': 'https://sucupira.capes.gov.br/sucupira/public/consultas/coleta/envioColeta/dadosFotoEnvioColeta.xhtml',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36 Edg/100.0.1185.44',
            'sec-ch-ua': '" Not A;Brand";v="99", "Chromium";v="100", "Microsoft Edge";v="100"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
        }
        return headers
    
    @cache
    def post(self):
        payload = {
            'form': 'form',
            'form:j_idt30:calendarioid': self.year_id,
            'form:j_idt30:inst:valueId': '',
            'form:j_idt30:inst:input': self.search_term,
            'form:j_idt30:j_idt395': '-1',
            'javax.faces.ViewState': self.viewstate,
            'javax.faces.source': 'form:j_idt30:inst:input',
            'javax.faces.partial.event': 'keyup',
            'javax.faces.partial.execute': 'form:j_idt30:inst:input form:j_idt30:inst:input',
            'javax.faces.partial.render': 'form:j_idt30:inst:listbox',
            'x': '132',
            'y': '404.46875',
            'AJAX:EVENTS_COUNT': '1',
            'javax.faces.partial.ajax': 'true',
        }

        response = requests.post(self.url, cookies=self.cookies, headers=self.headers(), data=payload)

        write_file(response.text, 'html', 'output/ListaUniversidades', self.search_term)
        sleep(random.uniform(0, 1.2))
        return response

    @cache
    def post_uid(self, university_id):
        self.post()
        payload = {
            'form': 'form',
            'form:j_idt30:calendarioid': self.year_id,
            'form:j_idt30:inst:valueId': '',
            'form:j_idt30:inst:input': self.search_term,
            'form:j_idt30:inst:listbox': university_id,
            'form:j_idt30:j_idt395': '-1',
            'javax.faces.ViewState': self.viewstate,
            'javax.faces.source': 'form:j_idt30:inst:listbox',
            'javax.faces.partial.event': 'change',
            'javax.faces.partial.execute': 'form:j_idt30:inst:listbox form:j_idt30:inst',
            'javax.faces.partial.render': 'form:j_idt30:inst:inst form:j_idt30:inst:valueId form:j_idt30:programa',
            'javax.faces.behavior.event': 'valueChange',
            'AJAX:EVENTS_COUNT': '1',
            'javax.faces.partial.ajax': 'true',
        }

        response = requests.post(self.url, cookies=self.cookies, headers=self.headers(), data=payload)
        write_file(response.text,'html', 'output/ListaProgramas', university_id)
        sleep(random.uniform(0, 1.2))
        return response
    
    @cache
    def post_program(self, university_id, university_name, program_id):
        self.post_uid(university_id)
        payload = {
            'form': 'form',
            'form:j_idt30:calendarioid': self.year_id,
            'form:j_idt30:inst:valueId': university_id,
            'form:j_idt30:inst:input': university_name,
            'form:j_idt30:j_idt395': program_id,
            'javax.faces.ViewState': self.viewstate,
            'javax.faces.source': 'form:consultar',
            'javax.faces.partial.event': 'click',
            'javax.faces.partial.execute': 'form:consultar @component',
            'javax.faces.partial.render': '@component',
            'javax.faces.behavior.event': 'action',
            'org.richfaces.ajax.component': 'form:consultar',
            'AJAX:EVENTS_COUNT': '1',
            'javax.faces.partial.ajax': 'true'
            }
        response = requests.post(self.url, cookies=self.cookies, headers=self.headers(), data=payload)
        write_file(response.text,'html', 'output/ListaFormulários', program_id)
        sleep(random.uniform(0, 1.2))
        return response
    
    @cache
    def post_form(self, university_id, university_name, program_id):
        self.post_program(university_id, university_name, program_id)
        payload = {
            'form': 'form',
            'form:j_idt30:calendarioid': self.year_id,
            'form:j_idt30:inst:valueId': university_id,
            'form:j_idt30:inst:input': university_name,
            'form:j_idt30:j_idt395': program_id,
            'form:j_idt92:j_idt252:j_idt2789:cmbPagina': '1',
            'javax.faces.ViewState': self.viewstate,
            'javax.faces.source': 'form:j_idt92:j_idt252:j_idt254',
            'javax.faces.partial.event': 'click',
            'javax.faces.partial.execute': 'form:j_idt92:j_idt312:j_idt314 @component',
            'javax.faces.partial.render': '@component',
            'javax.faces.behavior.event': 'action',
            'org.richfaces.ajax.component': 'form:j_idt92:j_idt312:j_idt314',
            'AJAX:EVENTS_COUNT': '1',
            'javax.faces.partial.ajax': 'true'
        }
        response = requests.post(self.url, cookies=self.cookies, headers=self.headers(), data=payload)
        write_file(response.text,'html', 'output/ListaDocente', program_id)
        sleep(random.uniform(0, 1.2))
        return response

    @cache
    def download_csv(self, university_id, university_name, program_id, codigo_programa):

        
        response = self.post_form(university_id, university_name, program_id)

        if 'mojarra' not in response.text:
            return

        form_id = response.text.split("mojarra.jsfcljs(document.getElementById('form'),{'")[1].split("'")[0].split(":")[-1]

        headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
            'Accept-Language': 'pt-BR,pt;q=0.9',
            'Cache-Control': 'max-age=0',
            'Connection': 'keep-alive',
            'DNT': '1',
            'Origin': 'https://sucupira.capes.gov.br',
            'Referer': 'https://sucupira.capes.gov.br/sucupira/public/consultas/coleta/envioColeta/dadosFotoEnvioColeta.xhtml',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'same-origin',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36 Edg/100.0.1185.44',
            'sec-ch-ua': '" Not A;Brand";v="99", "Chromium";v="100", "Microsoft Edge";v="100"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
        }
        data = {
        'form': 'form',
        'form:j_idt30:calendarioid': self.year_id,
        'form:j_idt30:inst:valueId': university_id,
        'form:j_idt30:inst:input': university_name,
        'form:j_idt30:j_idt395': program_id,
        'javax.faces.ViewState': self.viewstate,
        f'form:j_idt92:j_idt312:{form_id}': f'form:j_idt92:j_idt312:{form_id}',
        'portalPublico': 'true',
}
        response = requests.post(self.url, cookies=self.cookies, headers=headers, data=data)

        #write xlsx file
        write_file(response.content,'csv', f'output/dados_programas/{self.year}', f'{codigo_programa}',mode='wb')
        sleep(random.uniform(1, 1.5))
        return None

def write_file(content,ext, folder, filename, mode='w'):
    # Create a folder if it doesn't exist recursively
    if not path.exists(folder):
        makedirs(folder)
    # Write the file
    with open(f'{folder}/{filename}.{ext}', mode) as f:
        f.write(content)

def calendar_id(soup):
    soup = soup.find('select', {"id":"form:j_idt30:calendarioid"})
    data = {}
    for option in soup.find_all('option'):
        year = option.text.split(' ')[-1]
        year_id = option['value']
        data[year] = year_id
    return data
