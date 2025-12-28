# 🛒 MiniShop — E-commerce Web em Python

MiniShop é um **e-commerce web simples**, desenvolvido com **Python (Flask)**, **HTML, CSS e JavaScript**, com foco em **aprendizado, organização de código e boas práticas**.

O projeto foi pensado para **portfólio de desenvolvedor júnior**, simulando funcionalidades reais de um sistema comercial.

---

## 🚀 Funcionalidades

### 🛍️ Loja
- Listagem de produtos dinâmica
- Exibição de imagens, nome e preço
- Layout responsivo com cards
- Carrinho de compras funcional (JavaScript + localStorage)

### 🛒 Carrinho
- Adicionar produtos
- Remover produtos
- Cálculo automático do total
- Persistência no navegador

### 🔐 Área Administrativa
- Login simples com sessão
- CRUD completo de produtos:
  - Criar
  - Editar
  - Excluir
- Upload real de imagens
- Dados persistidos em banco SQLite

---

## 🧱 Tecnologias Utilizadas

### Backend
- Python 3
- Flask
- SQLite

### Frontend
- HTML5
- CSS3 (Flexbox / Grid)
- JavaScript (vanilla)

---

## 📁 Estrutura do Projeto

minishop/
├── app.py
├── init_db.py
├── database.db
├── models/
│ └── database.py
├── templates/
│ ├── admin/
│ │ ├── list.html
│ │ └── form.html
│ ├── base.html
│ ├── index.html
│ ├── cart.html
│ └── login.html
├── static/
│ ├── css/
│ │ └── style.css
│ ├── js/
│ │ ├── cart.js
│ │ ├── products.js
│ │ └── main.js
│ └── images/
└── requirements.txt


## ▶️ Como Executar o Projeto

### 1️⃣ Clonar o repositório
```bash
git clone https://github.com/seu-usuario/minishop.git
cd minishop


2️⃣ Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows


3️⃣ Instalar dependências
pip install -r requirements.txt


4️⃣ Inicializar o banco de dados
python init_db.py


5️⃣ Executar a aplicação
python app.py

Acesse no navegador:

http://127.0.0.1:5000


🔐 Login Administrativo

Para acessar a área administrativa:

URL: /login

Usuário: admin

Senha: 1234

⚠️ Credenciais fixas apenas para fins educacionais.




Objetivo do Projeto

Este projeto tem como objetivo demonstrar:

Lógica de programação

Integração frontend e backend

Organização de código

Persistência de dados

Noções básicas de segurança

Desenvolvimento de um sistema web funcional