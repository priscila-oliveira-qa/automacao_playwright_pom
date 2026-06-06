class LoginPage:
    def __init__(self, page):
        # O Playwright usa o 'page' para controlar o navegador
        self.page = page
        
        # Mapeamento dos elementos atualizados da tela
        self.input_usuario = "input[name='username']"
        self.input_senha = "input[name='password']"
        self.botao_entrar = "button[id='submit']"
        self.mensagem_erro = "#error"

    def acessar_pagina(self):
        # Acessa o site de testes seguro
        self.page.goto("https://practicetestautomation.com/practice-test-login/")

    def realizar_login(self, usuario, senha):
        # Ações do robô na tela
        self.page.fill(self.input_usuario, usuario)
        self.page.fill(self.input_senha, senha)
        self.page.click(self.botao_entrar)
        
    def obtener_mensagem_erro(self):
        # Retorna o texto do erro
        return self.page.locator(self.mensagem_erro).text_content()