# 🍔 Sistema de Lanchonete - Gestão Completa e Modular em Python

Este projeto é um sistema interativo de gerenciamento para lanchonete desenvolvido em **Python**. Construído diretamente para execução no terminal, ele simula todo o fluxo de atendimento — desde a apresentação de um cardápio estruturado até o controle e fechamento de pedidos — servindo como uma demonstração prática de código limpo, legível e bem arquitetado.

## 🚀 O que estou praticando?

Neste projeto, o foco principal foi elevar a qualidade do código e aplicar boas práticas de desenvolvimento de software:

* **Arquitetura Modular:** Divisão clara de responsabilidades em três módulos independentes (`cardapio.py`, `pedidos.py` e `main.py`), evitando um código monolítico e facilitando futuras expansões.
* **Separação entre Dados, Lógica e Interface:** Isolamento da definição dos produtos, das regras de gerenciamento de pedidos e do fluxo de menus/interação com o usuário.
* **Estruturas de Dados e Validação:** Uso organizado de coleções para armazenar itens, quantidades e preços, garantindo consistência nas entradas e cálculos do sistema.
* **Experiência no Terminal (UX):** Construção de uma navegação fluida e intuitiva no console, tornando o uso do programa agradável e direto.



## 🗂️ Estrutura e Arquitetura do Projeto

A organização em módulos permite entender rapidamente o papel de cada arquivo:

| Arquivo | Responsabilidade |
| --- | --- |
| **`cardapio.py`** | Centraliza a estrutura e a exibição dos itens disponíveis na lanchonete. |
| **`pedidos.py`** | Reúne a lógica de negócio responsável por registrar, manipular, calcular e gerenciar os pedidos dos clientes. |
| **`main.py`** | Atua como o ponto de entrada da aplicação, orquestrando os menus interativos e integrando o cardápio ao sistema de pedidos.

 |

## 🎮 Principais Funcionalidades

* **Consulta ao Cardápio:** Visualização organizada dos produtos disponíveis para escolha do cliente.
* **Gerenciamento de Pedidos:** Adição e controle dos itens solicitados, mantendo o fluxo de atendimento dinâmico.
* **Cálculo Automático:** Processamento dos valores dos pedidos com base nos itens selecionados.
* **Menu Interativo:** Navegação contínua no terminal até o encerramento da operação pelo usuário.



## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Ambiente:** Terminal / Console

## 📝 Como Executar

Para rodar o sistema na sua máquina, certifique-se de ter o **Python 3** instalado. Depois, basta seguir os passos abaixo:

1. Clone ou baixe este repositório.
2. Abra o terminal na pasta raiz do projeto.
3. Execute o comando:

```bash
python main.py

```

---

*Este projeto marca um salto importante na minha jornada de aprendizado, refletindo preocupação não apenas em fazer o código funcionar, mas em escrevê-lo de forma organizada, elegante e escalável.*
