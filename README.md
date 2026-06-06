# 🏛️ Automação de Testes com Playwright & Page Object Model (POM)

Projeto de automação de testes Web desenvolvido para aplicar os conceitos de **Arquitetura de Software**, **Clean Code** e **Testes Dinâmicos**. A suíte de testes simula fluxos de login (sucesso e exceção) em uma plataforma real utilizando as melhores práticas do mercado de Quality Assurance.

---

## 🚀 Tecnologias e Ferramentas Utilizadas

* **Python 3.11+** (Linguagem base)
* **Playwright** (Framework de automação ágil e assíncrono)
* **Pytest** (Framework de orquestração e execução dos testes)
* **Faker** (Biblioteca para geração de massa de dados dinâmica e aleatória)

---

## 🏛️ Arquitetura do Projeto: Page Object Model (POM)

O projeto foi estruturado utilizando o padrão de arquitetura **POM**, dividindo as responsabilidades do código para garantir alta manutenibilidade e escalabilidade:

* **`pages/`**: Contém as classes que representam as telas do sistema. Centraliza o mapeamento dos elementos HTML (seletores) e as ações que o usuário pode realizar.
* **`tests/`**: Contém os cenários de teste reais e as validações (*assertions*). Os testes não conhecem a estrutura do HTML, apenas consomem os métodos das páginas.
* **`conftest.py`**: Configuração global do ecossistema do Pytest para gerenciamento de caminhos do sistema (*sys.path*).
* **`pytest.ini`**: Configurações de execução (modo visual `--headed` e navegador padrão).

---

## 🔥 Diferenciais Técnicos Aplicados

1. **Massa de Dados Randômica:** No cenário de login inválido, a biblioteca `Faker` gera credenciais únicas a cada execução, garantindo que o sistema barra acessos não mapeados no banco de dados.
2. **Mitigação de Instabilidade (Flaky Tests):** Uso do mecanismo de *Auto-waiting* nativo do Playwright, eliminando esperas fixas desnecessárias (`time.sleep`) e tornando a execução robusta.
3. **Isolamento de Ambiente:** Uso de ambiente virtual do Python (`venv`) para blindagem de dependências.

---

## 🛠️ Como Executar o Projeto Localmente

### 1. Clonar o repositório
```bash
git clone [https://github.com/SEU_USUARIO/automacao_playwright_pom.git](https://github.com/SEU_USUARIO/automacao_playwright_pom.git)
cd automacao_playwright_pom