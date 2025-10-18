from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

opcoes = Options()
opcoes.add_experimental_option('detach', True)
servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico, options=opcoes)

navegador.get('https://www.youtube.com/')

navegador.find_element('xpath', '//*[@id="center"]/yt-searchbox/div[1]/form/input').send_keys('Lukynhas')
navegador.find_element('xpath', '//*[@id="center"]/yt-searchbox/button').click()

