import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from faker import Faker

# Inicializa o gerador de dados falsos
faker = Faker()

def test_login_com_sucesso(page):
    """Testa o cenário de login com credenciais válidas"""
    login_page = LoginPage(page)
    
    # 1. Acessa o site
    login_page.acessar_pagina()
    
    # 2. Executa a ação de login com dados corretos do site de teste
    login_page.realizar_login("student", "Password123")
    
    # 3. Validação (Assertion): Verifica se a URL mudou para a página de sucesso
    expect(page).to_have_url("https://practicetestautomation.com/logged-in-successfully/")


def test_login_com_dados_invalidos(page):
    """Testa o cenário de bloqueio usando dados dinâmicos do Faker"""
    login_page = LoginPage(page)
    
    # Gerando um usuário e senha aleatórios que não existem no banco
    usuario_falso = faker.user_name()
    senha_falsa = faker.password()
    
    # 1. Acessa o site
    login_page.acessar_pagina()
    
    # 2. Tenta logar com os dados gerados na hora pelo robô
    login_page.realizar_login(usuario_falso, senha_falsa)
    
    # 3. Validação: O elemento de erro deve ficar visível na tela
    # (O Playwright tem um auto-wait que espera o elemento aparecer antes de validar!)
    expect(page.locator(login_page.mensagem_erro)).to_be_visible()
