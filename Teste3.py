from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Configurar o WebDriver
chrome_options = webdriver.ChromeOptions()
prefs = {
    "download.default_directory": "C:/Downloads",  # Defina o diretório de download desejado
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
}
chrome_options.add_experimental_option("prefs", prefs)
driver = webdriver.Chrome(options=chrome_options)

# Acessar o site do DJE TJSP
driver.get("https://dje.tjsp.jus.br/cdje/index.do")
driver.maximize_window()

# Esperar a página carregar e localizar o campo de pesquisa
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "procura")))

# Inserir as palavras-chave e realizar a busca
campo_pesquisa = driver.find_element(By.ID, "procura")
campo_pesquisa.send_keys('"ART. 523 CPC" "cumprimento de sentença"')
campo_pesquisa.send_keys(Keys.RETURN)

# Aguardar o carregamento dos resultados
WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página"))
)

# Capturar os links das ocorrências
links_ocorrencias = driver.find_elements(By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página")

# Iterar sobre os links das ocorrências
for i, link in enumerate(links_ocorrencias):
    try:
        print(f"Acessando ocorrência {i+1}")

        # Clicar no link da ocorrência
        link.click()

        # Esperar nova aba ser aberta
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

        # Alternar para a nova aba
        driver.switch_to.window(driver.window_handles[1])

        # Esperar o botão de download estar presente e clicar nele
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Baixar')]"))
        ).click()

        # Esperar o download ser concluído
        time.sleep(5)  # Ajuste o tempo conforme necessário para o download

        # Fechar a aba atual (a segunda aba, índice 1)
        driver.close()

        # Voltar para a aba principal (a primeira aba, índice 0)
        driver.switch_to.window(driver.window_handles[0])

        time.sleep(2)

    except Exception as e:
        print(f"Erro ao processar ocorrência {i+1}: {e}")

    finally:
        # Voltar para a aba principal (a primeira aba, índice 0)
        driver.switch_to.window(driver.window_handles[0])

        time.sleep(2)

# Fechar o navegador
driver.quit()





# ***********************************   << FUNCIONA PERFEITO* >>  ***********************************

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import pyautogui
# import time

# # Configurar o WebDriver
# chrome_options = webdriver.ChromeOptions()
# driver = webdriver.Chrome(options=chrome_options)

# # Acessar o site do DJE TJSP
# driver.get("https://dje.tjsp.jus.br/cdje/index.do")
# driver.maximize_window()

# # Esperar a página carregar e localizar o campo de pesquisa
# WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "procura")))

# # Inserir as palavras-chave e realizar a busca
# campo_pesquisa = driver.find_element(By.ID, "procura")
# campo_pesquisa.send_keys('"ART. 523 CPC" "cumprimento de sentença"')
# campo_pesquisa.send_keys(Keys.RETURN)

# # Aguardar o carregamento dos resultados
# WebDriverWait(driver, 10).until(
#     EC.presence_of_all_elements_located((By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página"))
# )

# # Capturar os links das ocorrências
# links_ocorrencias = driver.find_elements(By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página")

# # Iterar sobre os links das ocorrências
# for i, link in enumerate(links_ocorrencias):
#     try:
#         print(f"Acessando ocorrência {i+1}")

#         # Clicar no link da ocorrência
#         link.click()

#         # Esperar nova aba ser aberta
#         WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

#         # Esperar o PDF carregar (ajuste este tempo conforme necessário)
#         time.sleep(3)

#         # Alternar para a nova aba
#         driver.switch_to.window(driver.window_handles[1])

#         # Posicionar o mouse sobre o botão "Baixar" (ajuste as coordenadas X e Y)
#         # Você pode usar o método displayMousePosition() do pyautogui para obter as coordenadas
#         pyautogui.moveTo(x=2450, y=310)  # Exemplo de coordenadas

#         # Clicar no botão "Baixar"
#         pyautogui.click()

#         # Esperar a tela de download abrir (ajuste este tempo conforme necessário)
#         time.sleep(3)

#         # Acionar a tecla "Salvar" (Enter)
#         pyautogui.press('enter')

#         # Esperar o download ser concluído e o PDF abrir
#         time.sleep(5)  # Aumentei o tempo para garantir a abertura do PDF

#         # Fechar a tela de visualização do PDF (Alt + F4)
#         pyautogui.hotkey('alt', 'f4')

#         # Esperar a tela de download fechar (ajuste este tempo conforme necessário)
#         time.sleep(2)

#     except Exception as e:
#         print(f"Erro ao processar ocorrência {i+1}: {e}")

#     finally:
#         # Fechar a aba atual (a segunda aba, índice 1)
#         driver.switch_to.window(driver.window_handles[1])  # Seleciona a segunda aba
#         driver.close()  # Fecha a aba

#         # Voltar para a aba principal (a primeira aba, índice 0)
#         driver.switch_to.window(driver.window_handles[0])

#         time.sleep(2)

# # Fechar o navegador
# driver.quit()




#--------------------------- EXEMPLO QUASE FUNCIONAL - VARIAS RESOLUÇÕES ------------------------------

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import pyautogui
# import time

# # Configurar o WebDriver
# chrome_options = webdriver.ChromeOptions()
# driver = webdriver.Chrome(options=chrome_options)

# # Acessar o site do DJE TJSP
# driver.get("https://dje.tjsp.jus.br/cdje/index.do")
# driver.maximize_window()

# # Esperar a página carregar e localizar o campo de pesquisa
# WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "procura")))

# # Inserir as palavras-chave e realizar a busca
# campo_pesquisa = driver.find_element(By.ID, "procura")
# campo_pesquisa.send_keys('"ART. 523 CPC" "cumprimento de sentença"')
# campo_pesquisa.send_keys(Keys.RETURN)

# # Aguardar o carregamento dos resultados
# WebDriverWait(driver, 10).until(
#     EC.presence_of_all_elements_located((By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página"))
# )

# # Capturar os links das ocorrências
# links_ocorrencias = driver.find_elements(By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página")

# # Resolução base (Quad HD)
# x_base_quadhd = 2560
# y_base_quadhd = 1440
# x_quadhd = 2450
# y_quadhd = 310

# # Resolução Full HD
# x_base_fhd = 1920
# y_base_fhd = 1080

# # Resolução HD
# x_base_hd = 1280
# y_base_hd = 720

# # Iterar sobre os links das ocorrências
# for i, link in enumerate(links_ocorrencias):
#     try:
#         print(f"Acessando ocorrência {i+1}")

#         # Clicar no link da ocorrência
#         link.click()

#         # Esperar nova aba ser aberta
#         WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

#         # Esperar o PDF carregar (ajuste este tempo conforme necessário)
#         time.sleep(3)

#         # Alternar para a nova aba
#         driver.switch_to.window(driver.window_handles[1])

#         # Obter resolução da tela
#         screen_width, screen_height = pyautogui.size()

#         # Calcular fatores de escala para Full HD
#         escala_x_fhd = screen_width / x_base_fhd
#         escala_y_fhd = screen_height / y_base_fhd

#         # Calcular fatores de escala para HD
#         escala_x_hd = screen_width / x_base_hd
#         escala_y_hd = screen_height / y_base_hd

#         # Adaptar coordenadas para Full HD
#         x_adaptado_fhd = int(x_quadhd * (x_base_fhd / x_base_quadhd))
#         y_adaptado_fhd = int(y_quadhd * (y_base_fhd / y_base_quadhd))

#         # Adaptar coordenadas para HD
#         x_adaptado_hd = int(x_quadhd * (x_base_hd / x_base_quadhd))
#         y_adaptado_hd = int(y_quadhd * (y_base_hd / y_base_quadhd))

#         # Escolher coordenadas adaptadas
#         if screen_width == x_base_fhd and screen_height == y_base_fhd:
#             x_adaptado = x_adaptado_fhd
#             y_adaptado = y_adaptado_fhd
#         elif screen_width == x_base_hd and screen_height == y_base_hd:
#             x_adaptado = x_adaptado_hd
#             y_adaptado = y_adaptado_hd
#         else:  # Caso contrário, usar Quad HD como base
#             escala_x = screen_width / x_base_quadhd
#             escala_y = screen_height / y_base_quadhd
#             x_adaptado = int(x_quadhd * escala_x)
#             y_adaptado = int(y_quadhd * escala_y)

#         # Posicionar o mouse sobre o botão "Baixar" (coordenadas adaptadas)
#         pyautogui.moveTo(x=x_adaptado, y=y_adaptado)

#         # Clicar no botão "Baixar"
#         pyautogui.click()

#         # Esperar a tela de download abrir (ajuste este tempo conforme necessário)
#         time.sleep(3)

#         # Acionar a tecla "Salvar" (Enter)
#         pyautogui.press('enter')

#         # Esperar o download ser concluído e o PDF abrir
#         time.sleep(5)  # Aumentei o tempo para garantir a abertura do PDF

#         # Fechar a tela de visualização do PDF (Alt + F4)
#         pyautogui.hotkey('alt', 'f4')

#         # Esperar a tela de download fechar (ajuste este tempo conforme necessário)
#         time.sleep(2)

#     except Exception as e:
#         print(f"Erro ao processar ocorrência {i+1}: {e}")

#     finally:
#         # Fechar a aba atual (a segunda aba, índice 1)
#         driver.switch_to.window(driver.window_handles[1])  # Seleciona a segunda aba
#         driver.close()  # Fecha a aba

#         # Voltar para a aba principal (a primeira aba, índice 0)
#         driver.switch_to.window(driver.window_handles[0])

#         time.sleep(2)

# # Fechar o navegador
# driver.quit()


# --------------- EXEMPLO FUNCIONAL - Bruno Sheilla-----------------------------------------------------------------------------------

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import pyautogui
# import time
# import os

# # Configurar o WebDriver
# chrome_options = webdriver.ChromeOptions()
# driver = webdriver.Chrome(options=chrome_options)

# # Acessar o site do DJE TJSP
# driver.get("https://dje.tjsp.jus.br/cdje/index.do")
# driver.maximize_window()

# # Esperar a página carregar e localizar o campo de pesquisa
# WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "procura")))

# # Inserir as palavras-chave e realizar a busca
# campo_pesquisa = driver.find_element(By.ID, "procura")
# campo_pesquisa.send_keys('"ART. 523 CPC" "cumprimento de sentença"')
# campo_pesquisa.send_keys(Keys.RETURN)

# # Aguardar o carregamento dos resultados
# WebDriverWait(driver, 10).until(
#     EC.presence_of_all_elements_located((By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página")))

# # Capturar os links das ocorrências
# links_ocorrencias = driver.find_elements(By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página")

# # Iterar sobre os links das ocorrências
# for i, link in enumerate(links_ocorrencias):
#     try:
#         print(f"Acessando ocorrência {i+1}")

#         # Clicar no link da ocorrência
#         link.click()

#         # Esperar nova aba ser aberta
#         WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

#         # Esperar o PDF carregar (ajuste este tempo conforme necessário)
#         time.sleep(2)

#         # Posicionar o mouse sobre o botão "Baixar" (ajuste as coordenadas X e Y)
#         # Você pode usar o método displayMousePosition() do pyautogui para obter as coordenadas
#         pyautogui.moveTo(x=2450, y=310)  # Exemplo de coordenadas

#         # Clicar no botão "Baixar"
#         pyautogui.click()

#         # Esperar a tela de download abrir (ajuste este tempo conforme necessário)
#         time.sleep(2)

#         # Acionar a tecla "Salvar" (Enter)
#         pyautogui.press('enter')

#         # Esperar o download ser concluído e o PDF abrir
#         time.sleep(5)  # Aumentei o tempo para garantir a abertura do PDF

#         # Fechar a tela de visualização do PDF (Alt + F4)
#         pyautogui.hotkey('alt', 'f4')

#         # Esperar a tela de download fechar (ajuste este tempo conforme necessário)
#         time.sleep(2)

#     except Exception as e:
#         print(f"Erro ao processar ocorrência {i+1}: {e}")

#     finally:
#         # Fechar a aba atual e voltar para a principal
#         driver.close()
#         driver.switch_to.window(driver.window_handles[0])
#         time.sleep(2)

# # Fechar o navegador
# driver.quit()

#-----------------------------------------------------------------------------------------------

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import pyautogui
# import time

# # Configurar o WebDriver
# chrome_options = webdriver.ChromeOptions()
# driver = webdriver.Chrome(options=chrome_options)

# # Acessar o site do DJE TJSP
# driver.get("https://dje.tjsp.jus.br/cdje/index.do")
# driver.maximize_window()

# # Esperar a página carregar e localizar o campo de pesquisa
# WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "procura")))

# # Inserir as palavras-chave e realizar a busca
# campo_pesquisa = driver.find_element(By.ID, "procura")
# campo_pesquisa.send_keys('"ART. 523 CPC" "cumprimento de sentença"')
# campo_pesquisa.send_keys(Keys.RETURN)

# # Aguardar o carregamento dos resultados
# WebDriverWait(driver, 10).until(
#     EC.presence_of_all_elements_located((By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página")))

# # Capturar os links das ocorrências
# links_ocorrencias = driver.find_elements(By.PARTIAL_LINK_TEXT, "ocorrência encontrada nesta página")

# # Iterar sobre os links das ocorrências
# for i, link in enumerate(links_ocorrencias):
#     try:
#         print(f"Acessando ocorrência {i+1}")

#         # Clicar no link da ocorrência
#         link.click()

#         # Esperar nova aba ser aberta
#         WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

#         # Esperar o PDF carregar (ajuste este tempo conforme necessário)
#         time.sleep(3)

#         # Posicionar o mouse sobre o botão "Baixar" (ajuste as coordenadas X e Y)
#         # Você pode usar o método displayMousePosition() do pyautogui para obter as coordenadas
#         pyautogui.moveTo(x=2450, y=310)  # Exemplo de coordenadas

#         # Clicar no botão "Baixar"
#         pyautogui.click()

#         # Esperar a tela de download abrir (ajuste este tempo conforme necessário)
#         time.sleep(3)

#         # Acionar a tecla "Salvar" (Enter)
#         pyautogui.press('enter')

#         # Esperar o download ser concluído e o PDF abrir
#         time.sleep(2)

#         # Fechar a tela de visualização do PDF (Alt + F4)
#         pyautogui.hotkey('alt', 'f4')

#     except Exception as e:
#         print(f"Erro ao processar ocorrência {i+1}: {e}")

#     finally:
#         # Fechar a aba atual e voltar para a principal
#         driver.close()
#         driver.switch_to.window(driver.window_handles[0])
#         time.sleep(2)

# # Fechar o navegador
# driver.quit()