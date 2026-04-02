# Sistema de Coleção de Jogos - Passo a Passo para Alunos

## 📖 Documentação
- **[REGRAS.md](REGRAS.md)**: Objetivos, regras de negócio e próximos desafios

## Introdução
Este projeto é um sistema de coleção de jogos usando Flask e MySQL. Vamos aprender a conectar uma aplicação web a um banco de dados, implementando operações CRUD (Create, Read, Update, Delete) para gêneros, jogos e listas personalizadas.

**Antes de começar, leia o [REGRAS.md](REGRAS.md) para entender os objetivos e regras do sistema!**

## Estrutura do Banco de Dados

### Modelo Conceitual
- **Gêneros**: Classificam os jogos (RPG, Ação, etc.)
- **Jogos**: Os jogos em si, com título, ano de lançamento e gênero
- **Listas**: Coleções personalizadas de jogos (ex: Favoritos, Quero Jogar)
- **Lista_Jogo**: Relacionamento muitos-para-muitos entre listas e jogos

### Esquema Físico (SQL para MySQL)

```sql
CREATE DATABASE IF NOT EXISTS `colecao_jogos` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `colecao_jogos`;

CREATE TABLE `genero` (
  `id` int(11) NOT NULL,
  `nome` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `jogo` (
  `id` int(11) NOT NULL,
  `titulo` varchar(100) NOT NULL,
  `ano_lancamento` int(11) DEFAULT NULL,
  `genero_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `lista` (
  `id` int(11) NOT NULL,
  `nome` varchar(100) NOT NULL,
  `descricao` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

CREATE TABLE `lista_jogo` (
  `lista_id` int(11) NOT NULL,
  `jogo_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Índices e chaves
ALTER TABLE `genero` ADD PRIMARY KEY (`id`);
ALTER TABLE `jogo` ADD PRIMARY KEY (`id`), ADD KEY `genero_id` (`genero_id`);
ALTER TABLE `lista` ADD PRIMARY KEY (`id`);
ALTER TABLE `lista_jogo` ADD PRIMARY KEY (`lista_id`,`jogo_id`), ADD KEY `jogo_id` (`jogo_id`);

-- Auto increment
ALTER TABLE `genero` MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;
ALTER TABLE `jogo` MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;
ALTER TABLE `lista` MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

-- Foreign keys
ALTER TABLE `jogo` ADD CONSTRAINT `jogo_ibfk_1` FOREIGN KEY (`genero_id`) REFERENCES `genero` (`id`) ON DELETE SET NULL;
ALTER TABLE `lista_jogo` ADD CONSTRAINT `lista_jogo_ibfk_1` FOREIGN KEY (`lista_id`) REFERENCES `lista` (`id`) ON DELETE CASCADE;
ALTER TABLE `lista_jogo` ADD CONSTRAINT `lista_jogo_ibfk_2` FOREIGN KEY (`jogo_id`) REFERENCES `jogo` (`id`) ON DELETE CASCADE;
```

### 📊 Dados Iniciais

Após criar as tabelas, execute estes inserts para popular o banco com dados de exemplo:

```sql
-- Inserir gêneros
INSERT INTO genero (nome) VALUES
('RPG'),
('Ação'),
('Aventura'),
('Esporte'),
('Corrida');

-- Inserir jogos
INSERT INTO jogo (titulo, ano_lancamento, genero_id) VALUES
('The Witcher 3', 2015, 1),
('Elden Ring', 2022, 1),
('God of War', 2018, 3),
('FIFA 24', 2023, 4),
('Forza Horizon 5', 2021, 5),
('Doom Eternal', 2020, 2);

-- Inserir listas
INSERT INTO lista (nome, descricao) VALUES
('Quero jogar', 'Jogos que estão na minha fila'),
('Favoritos', 'Os melhores de todos os tempos');

-- Relacionar jogos às listas
INSERT INTO lista_jogo (lista_id, jogo_id) VALUES
(1, 1),  -- Quero jogar: The Witcher 3
(1, 3),  -- Quero jogar: God of War
(1, 6),  -- Quero jogar: Doom Eternal
(2, 2),  -- Favoritos: Elden Ring
(2, 3);  -- Favoritos: God of War
```

## Passo a Passo Detalhado

### 1. Preparação do Ambiente

#### 1.1 Instalar Python
- Baixe e instale Python 3.8+ do site oficial (python.org)
- **Por quê?** Python é a linguagem que vamos usar para o backend da aplicação.

#### 1.2 Instalar XAMPP
- Baixe e instale XAMPP do site apachefriends.org
- Inicie o MySQL no painel de controle do XAMPP
- **Por quê?** XAMPP nos dá um servidor MySQL local para armazenar nossos dados.

#### 1.3 Clonar o Repositório
- No GitHub, crie um repositório vazio
- Clone-o para sua máquina: `git clone <url-do-repositorio>`
- **Por quê?** Git nos ajuda a versionar o código e colaborar.

### 2. Configuração do Projeto

#### 2.1 Criar Ambiente Virtual
```bash
# No diretório do projeto
python -m venv venv
```
- Ative o venv: 
  - **Windows PowerShell**: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` (uma vez), depois `venv\Scripts\activate`
  - **Windows CMD**: `venv\Scripts\activate`
  - **Linux/Mac**: `source venv/bin/activate`
- **Por quê?** Ambiente virtual isola as dependências do projeto.

#### 2.2 Instalar Dependências
```bash
pip install -r requirements.txt
```
- **Por quê?** Instala Flask e outras bibliotecas necessárias.

#### 2.3 Configurar .gitignore
- O arquivo .gitignore já está criado
- **Por quê?** Evita subir arquivos desnecessários (como venv) para o Git.

### 3. Criar o Banco de Dados

#### 3.1 Executar o Script SQL
- Abra phpMyAdmin (no XAMPP, acesse localhost/phpmyadmin)
- Execute o script SQL acima para criar as tabelas
- **Por quê?** Precisamos das tabelas antes de conectar a aplicação.

### 4. Estrutura da Aplicação Flask

#### 4.1 Arquivo run.py
- Ponto de entrada da aplicação
- **Por quê?** Inicia o servidor Flask.

#### 4.2 Pasta app/
- `__init__.py`: Inicializa a aplicação Flask e extensões
- `models.py`: Define as tabelas do banco usando SQLAlchemy
- `routes.py`: Define as rotas (URLs) e lógica do CRUD
- `templates/`: Arquivos HTML para a interface
- `static/`: CSS, JS, imagens
- **Por quê?** Organização modular do código.

#### 4.3 Configuração (config.py)
- Define configurações como chave secreta e URI do banco
- **Por quê?** Centraliza configurações para facilitar mudanças.

### 5. Implementação do CRUD

#### 5.1 Modelos (models.py)
- Classes que representam as tabelas
- Relacionamentos definidos com SQLAlchemy
- **Por quê?** Abstrai o banco de dados em objetos Python.

#### 5.2 Rotas (routes.py)
- Funções que respondem às URLs
- Implementam Create, Read, Update, Delete
- **Por quê?** Conectam a interface web à lógica de negócio.

#### 5.3 Templates HTML
- Interface do usuário usando Jinja2
- Herança de templates (base.html)
- **Por quê?** Separa apresentação da lógica.

### 6. Executar a Aplicação

#### 6.1 Inicializar Migrations
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```
- **Por quê?** SQLAlchemy-Migrate gerencia mudanças no esquema do banco.

#### 6.2 Rodar o Servidor
```bash
python run.py
```
- Acesse http://localhost:5000
- **Por quê?** Inicia o servidor de desenvolvimento.

## 🎯 Status Atual do Projeto

### ✅ **Implementado e Funcionando**
- [x] Estrutura Flask completa (app, routes, models, templates)
- [x] Conexão com MySQL usando SQLAlchemy
- [x] CRUD completo para Gêneros, Jogos e Listas
- [x] Interface web responsiva com Bootstrap
- [x] Arquivos estáticos (CSS, JS) preparados
- [x] Dados iniciais populados no banco
- [x] Documentação completa (README + REGRAS)

### 🚧 **Próximos Passos Imediatos** (em ordem de prioridade)

#### **Passo 1: Gestão de Jogos em Listas** ⭐⭐⭐
```bash
# Implementar:
# - Rota para adicionar jogo a uma lista
# - Rota para remover jogo de uma lista
# - Template para gerenciar jogos da lista
# - Validação para não duplicar jogos na mesma lista
```

#### **Passo 2: Melhorar Interface** ⭐⭐
```bash
# Implementar:
# - Página de detalhes da lista mostrando jogos
# - Busca e filtros de jogos
# - Paginação para listas grandes
# - Validação de formulários no frontend
```

#### **Passo 3: Funcionalidades Avançadas** ⭐
```bash
# Implementar:
# - Sistema de usuários (login/registro)
# - Avaliação de jogos (estrelas)
# - Upload de imagens de capa
# - API REST básica
```

## 🧪 Como Testar o Sistema Atual

### **Teste Básico - Após setup:**
```bash
# 1. Ativar ambiente virtual
venv\Scripts\activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Executar migrações
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# 4. Executar inserts iniciais no phpMyAdmin

# 5. Rodar aplicação
python run.py

# 6. Testar no navegador:
# - http://localhost:5000 (página inicial)
# - Criar/editar/deletar gêneros
# - Criar/editar/deletar jogos
# - Criar/editar/deletar listas
```

### **Possíveis Problemas e Soluções:**

#### ❌ **Erro de conexão MySQL**
```
sqlalchemy.exc.OperationalError: (2003, "Can't connect to MySQL server")
```
**Solução:** Verificar se XAMPP/MySQL está rodando na porta 3306

#### ❌ **Erro de import Flask**
```
ModuleNotFoundError: No module named 'flask'
```
**Solução:** Executar `pip install -r requirements.txt` no ambiente virtual

#### ❌ **Erro de migrations**
```
alembic.util.exc.CommandError: Can't locate revision identified by 'head'
```
**Solução:** Deletar pasta `migrations/` e executar novamente `flask db init`

## 📋 Checklist para Continuação

- [ ] Ambiente virtual ativado
- [ ] Dependências instaladas
- [ ] XAMPP/MySQL rodando
- [ ] Banco criado e populado
- [ ] Aplicação executando em http://localhost:5000
- [ ] CRUD básico testado e funcionando

## 🎓 Para Professores/Alunos

Este projeto está **100% funcional** no estado atual. Os alunos podem:

1. **Executar e testar** o CRUD básico
2. **Entender a arquitetura** Flask
3. **Aprender relacionamentos** SQL
4. **Praticar Git** e versionamento
5. **Continuar desenvolvimento** seguindo as REGRAS.md

**Próxima aula:** Implementar gestão de jogos em listas (relacionamento N:M funcional)

---

**🚀 O projeto está pronto para ser continuado em qualquer computador!**

### 7. Testar o CRUD

#### 7.1 Gêneros
- Criar, listar, editar, deletar gêneros

#### 7.2 Jogos
- Criar jogos associados a gêneros (com título e ano de lançamento)
- Listar, editar, deletar jogos

#### 7.3 Listas
- Gerenciar listas personalizadas
- (Futuramente: adicionar/remover jogos das listas)

### 8. Versionamento com Git

#### 8.1 Comandos Básicos
```bash
git add .
git commit -m "Implementação inicial do CRUD"
git push origin main
```
- **Por quê?** Salva versões do código e permite colaboração.

## Conceitos Aprendidos

1. **Modelagem de Dados**: Relacionamentos 1:N (gênero-jogo) e N:M (lista-jogo)
2. **SQL**: Criação de tabelas, chaves estrangeiras e constraints
3. **Flask**: Framework web em Python com SQLAlchemy ORM
4. **HTML/CSS**: Interface web básica com Bootstrap
5. **Git**: Controle de versão
6. **Ambientes Virtuais**: Isolamento de dependências

## Próximos Passos

- Implementar a gestão de jogos em listas (adicionar/remover jogos das listas)
- Adicionar validação de formulários
- Melhorar o design da interface
- Adicionar autenticação de usuários
- Implementar filtros e buscas

## Dicas para Alunos

- Sempre teste cada funcionalidade após implementar
- Use nomes descritivos para variáveis e funções
- Comente o código quando necessário
- Faça commits frequentes no Git
- Leia mensagens de erro com atenção