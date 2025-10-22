

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Configurar o WebDriver para permitir downloads automáticos
download_dir = "/downloads"  # Substitua pelo caminho do seu diretório de downloads

chrome_options = webdriver.ChromeOptions()
prefs = {
    "download.default_directory": download_dir,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "plugins.always_open_pdf_externally": True
}
chrome_options.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(options=chrome_options)

# Abrir a página do Diário da Justiça Eletrônico do TJSP
driver.get('https://dje.tjsp.jus.br/cdje/index.do;jsessionid=490A19C560DB4F5758B60F3CE37E2D3A.cdje1')

# Esperar a nova página carregar
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'procura')))

# Encontrar o campo de pesquisa avançada pelo ID e inserir as palavras-chave
campo_pesquisa = driver.find_element(By.ID, 'procura')
campo_pesquisa.send_keys('"ART. 523 CPC" "cumprimento de sentença"')
campo_pesquisa.send_keys(Keys.RETURN)

# Esperar os resultados carregarem
WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.PARTIAL_LINK_TEXT, 'ocorrência encontrada nesta página')))

# Extrair todos os links das ocorrências
links_ocorrencias = driver.find_elements(By.PARTIAL_LINK_TEXT, 'ocorrência encontrada nesta página')

# Iterar sobre os links das ocorrências e clicar neles para iniciar o download dos PDFs
for i, link in enumerate(links_ocorrencias):
    try:
        # Obter as coordenadas (x, y) do link
        localizacao = link.location
        coordenadas = (localizacao['x'], localizacao['y'])

        # Exibir as coordenadas do link
        print(f"Link {i + 1} - Coordenadas (x, y): {coordenadas}")

        # Clicar no link para abrir a página da ocorrência
        link.click()

        # Esperar até que uma nova aba seja aberta
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))


        pdf_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, 'Abrir'))
        )
        pdf_link.click()









        # # Obter todos os identificadores de janela
        # janelas = driver.window_handles

        # # Alternar para a nova aba
        # for janela in janelas:
        #     if janela != driver.current_window_handle:
        #         driver.switch_to.window(janela)
        #         break

        # # Esperar a nova página carregar completamente
        # WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, 'body')))

        # # Verificar se a página resultou em um erro 404
        # if "404" in driver.title or "Página não encontrada" in driver.page_source:
        #     raise Exception("Página não encontrada (404)")

        # # Procurar e clicar no link do PDF (ajuste conforme necessário)
        # pdf_link = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, 'PDF')))
        # pdf_link.click()

        # # Procurar e clicar no botão "Abrir" para iniciar o download do PDF (ajuste conforme necessário)
        # botao_abrir = WebDriverWait(driver, 10).until(
        # EC.element_to_be_clickable((By.XPATH, '//a[contains(text(), "Abrir")]')))
        # print(botao_abrir.text)
        # botao_abrir.click()

        # Esperar um tempo para garantir que o download seja iniciado
        time.sleep(5)

    except Exception as e:
        # Caso ocorra algum erro, exibir uma mensagem de erro
        print(f"Erro ao tentar fazer o download do PDF na ocorrência {i + 1}: {e}")

    finally:
        # Fechar a aba atual
        driver.close()

        # Voltar para a aba original
        driver.switch_to.window(driver.window_handles[0])

        # Esperar a página carregar novamente (opcional)
        time.sleep(2)

# Fechar o navegador
driver.quit()
