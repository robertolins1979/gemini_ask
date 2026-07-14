# Gemini Ask

> Script Python simples utilizando a API do Gemini para fazer perguntas diretamente pelo terminal e receber respostas rápidas.

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.13-blue.svg) ![UV](https://img.shields.io/badge/Package_Manager-UV-7a2eec.svg) ![Gemini API](https://img.shields.io/badge/Gemini_API-2.5_Flash-orange.svg) ![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## 📋 Sobre o Projeto

Este projeto consiste em um script Python leve e direto que permite fazer perguntas ao modelo **Gemini 2.5 Flash** através da nova SDK `google-genai`. Ele aceita perguntas tanto interativamente (via console de entrada) quanto diretamente por argumentos na linha de comando.

### 🗂️ Estrutura de Pastas e Arquivos

* **`main.py`**: O script Python principal responsável por configurar o suporte UTF-8, carregar as variáveis de ambiente, tratar argumentos de terminal, instanciar o cliente e exibir a resposta.
* **`.env`**: Arquivo de configuração de ambiente para armazenamento da chave da API do Gemini (excluído do controle de versão).
* **`.gitignore`**: Arquivo que instrui o git a ignorar pastas virtuais, chaves de API e arquivos temporários.
* **`pyproject.toml` & `uv.lock`**: Arquivos de gerenciamento de dependências e travamento de versões gerados e gerenciados pelo **UV**.

---

## 🚀 Instalação e Execução

### Pré-requisitos
* Ter o gerenciador de pacotes [UV](https://github.com/astral-sh/uv) instalado no sistema.

### Passo 1: Configurar Variáveis de Ambiente
Crie ou edite o arquivo `.env` na raiz do projeto e configure a sua chave do Gemini:
```env
GEMINI_API_KEY=sua_chave_de_api_aqui
```

### Passo 2: Executar o Projeto
O `uv` gerencia o ambiente virtual automaticamente. Para executar o script, você pode optar por duas formas:

#### 1. Modo Interativo
Execute o script sem argumentos e digite a pergunta quando solicitado:
```bash
uv run python main.py
```

#### 2. Modo Direto (Argumento de Linha de Comando)
Envie a pergunta diretamente ao chamar o script:
```bash
uv run python main.py "Qual o maior oceano do mundo?"
```

---

## 👤 Desenvolvedor

* **Nome:** Roberto Lins
* **E-mail:** [robertolins1979@gmail.com](mailto:robertolins1979@gmail.com)

---

## ⚖️ Licença

Este projeto é de código aberto e está licenciado sob os termos da licença MIT.
