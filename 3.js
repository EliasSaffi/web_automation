const { Builder, By, Key, until } = require('selenium-webdriver');
const chrome = require('selenium-webdriver/chrome');
const path = require('path');

// Configurar diretório de download
const downloadDir = path.resolve(__dirname, 'downloads');
const options = new chrome.Options();
options.setUserPreferences({
    'download.default_directory': downloadDir,
    'download.prompt_for_download': false,
    'download.directory_upgrade': true,
    'plugins.always_open_pdf_externally': true
});

(async function scrapeTJSP() {
    let driver = await new Builder().forBrowser('chrome').setChromeOptions(options).build();
    try {
        // Abrir a página do Diário da Justiça Eletrônico do TJSP
        await driver.get('https://dje.tjsp.jus.br/cdje/index.do');

        // Esperar o campo de pesquisa avançada carregar
        await driver.wait(until.elementLocated(By.id('procura')), 10000);
        
        // Inserir as palavras-chave no campo de pesquisa
        let campoPesquisa = await driver.findElement(By.id('procura'));
        await campoPesquisa.sendKeys('"ART. 523 CPC" "cumprimento de sentença"', Key.RETURN);

        // Esperar os resultados carregarem
        await driver.wait(until.elementsLocated(By.partialLinkText('ocorrência encontrada nesta página')), 10000);

        // Extrair todos os links das ocorrências
        let linksOcorrencias = await driver.findElements(By.partialLinkText('ocorrência encontrada nesta página'));

        for (let i = 0; i < linksOcorrencias.length; i++) {
            try {
                // Obter coordenadas do link (opcional)
                let location = await linksOcorrencias[i].getRect();
                console.log(`Link ${i + 1} - Coordenadas (x, y): (${location.x}, ${location.y})`);

                // Obter a janela atual antes de abrir um novo link
                let originalWindow = await driver.getWindowHandle();

                // Abrir link em nova aba
                await linksOcorrencias[i].click();
                await driver.wait(async () => {
                    let handles = await driver.getAllWindowHandles();
                    return handles.length > 1;
                }, 10000);

                let windows = await driver.getAllWindowHandles();
                let newWindow = windows.find(w => w !== originalWindow);
                if (!newWindow) throw new Error("Nova janela não encontrada");

                await driver.switchTo().window(newWindow);

                // Esperar página carregar completamente
                await driver.wait(until.elementLocated(By.tagName('body')), 10000);

                // Verificar erro 404
                let title = await driver.getTitle();
                let pageSource = await driver.getPageSource();
                if (title.includes("404") || pageSource.includes("Página não encontrada")) {
                    throw new Error("Página não encontrada (404)");
                }

                // Procurar e clicar no link do PDF
                let pdfLink;
                try {
                    pdfLink = await driver.wait(until.elementLocated(By.partialLinkText('PDF')), 10000);
                } catch (error) {
                    console.error(`Erro: Link do PDF não encontrado na ocorrência ${i + 1}. Pulando para a próxima.`);
                    continue;
                }
                await pdfLink.click();

                // Clicar no botão "Abrir" para iniciar o download
                let botaoAbrir = await driver.wait(
                    until.elementLocated(By.xpath('//a[contains(text(), "Abrir")]')),
                    10000
                );
                await botaoAbrir.click();

                // Aguardar até que o arquivo tenha sido baixado com sucesso
                await driver.wait(async () => {
                    // Verifica se o arquivo foi baixado verificando a presença do arquivo na pasta de downloads
                    const fs = require('fs');
                    const files = fs.readdirSync(downloadDir);
                    return files.some(file => file.endsWith('.pdf')); // Ajuste conforme o tipo de arquivo
                }, 30000); // Aguarda até 30 segundos para o download completar
            } catch (error) {
                console.error(`Erro ao tentar fazer o download do PDF na ocorrência ${i + 1}: ${error.message}`);
            } finally {
                let windows = await driver.getAllWindowHandles();
                if (windows.length > 1) {
                    await driver.close();
                    await driver.switchTo().window(windows[0]);
                }
                await driver.sleep(2000);
            }
        }
    } catch (error) {
        console.error('Erro geral:', error);
    } finally {
        await driver.quit();
    }
})();
