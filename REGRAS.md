# 🎮 Sistema de Coleção de Jogos - Regras e Objetivos

## 🎯 Objetivo do Sistema

Criar um sistema web completo para organizar e gerenciar uma coleção pessoal de jogos, permitindo aos usuários categorizar jogos por gênero, criar listas personalizadas e manter um controle organizado de sua biblioteca de jogos.

## 📋 Funcionalidades Principais

### ✅ Já Implementadas
- [x] **CRUD de Gêneros**: Criar, listar, editar e deletar gêneros de jogos
- [x] **CRUD de Jogos**: Gerenciar jogos com título, ano de lançamento e gênero
- [x] **CRUD de Listas**: Criar listas personalizadas (Favoritos, Quero Jogar, etc.)
- [x] **Interface Web**: Páginas HTML responsivas com Bootstrap
- [x] **Banco de Dados**: MySQL com relacionamentos 1:N e N:M
- [x] **ORM SQLAlchemy**: Abstração do banco de dados em Python

### 🚧 Próximas Funcionalidades a Implementar

#### 1. **Gestão de Jogos em Listas**
- [ ] Adicionar jogos às listas
- [ ] Remover jogos das listas
- [ ] Visualizar jogos de uma lista específica
- [ ] Contador de jogos por lista

#### 2. **Melhorias na Interface**
- [ ] Validação de formulários (campos obrigatórios, formatos)
- [ ] Mensagens de erro e sucesso mais detalhadas
- [ ] Paginação para listas longas
- [ ] Busca e filtros de jogos

#### 3. **Funcionalidades Avançadas**
- [ ] Sistema de usuários (login/registro)
- [ ] Avaliação de jogos (estrelas)
- [ ] Upload de imagens de capa dos jogos
- [ ] Exportar listas para PDF/Excel
- [ ] API REST para integração com outros sistemas

## 🏗️ Regras de Negócio

### Gêneros
- Nome deve ser único
- Não pode ser vazio
- Exemplos: RPG, Ação, Aventura, Esporte, Corrida

### Jogos
- Título é obrigatório e único
- Ano de lançamento é opcional (deve ser um número válido se informado)
- Deve estar associado a um gênero
- Um jogo pode estar em múltiplas listas

### Listas
- Nome é obrigatório
- Descrição é opcional
- Uma lista pode conter múltiplos jogos
- Um jogo pode estar em múltiplas listas

### Relacionamentos
- **Gênero → Jogos**: Um gênero pode ter muitos jogos (1:N)
- **Listas ↔ Jogos**: Uma lista pode ter muitos jogos, e um jogo pode estar em muitas listas (N:M)

## 🛠️ Como Continuar o Desenvolvimento

### Passo 1: Implementar Gestão de Jogos em Listas
1. Criar rota para adicionar jogo a uma lista
2. Criar rota para remover jogo de uma lista
3. Atualizar template de listas para mostrar jogos
4. Criar página de detalhes da lista

### Passo 2: Melhorar Formulários
1. Adicionar validação JavaScript
2. Usar Flask-WTF para validação server-side
3. Melhorar mensagens de erro

### Passo 3: Sistema de Usuários
1. Criar modelo Usuario
2. Implementar autenticação com Flask-Login
3. Associar listas a usuários

### Passo 4: Interface Melhorada
1. Adicionar CSS customizado
2. Implementar design responsivo
3. Adicionar ícones e imagens

## 📊 Estrutura de Dados Atual

```
Gêneros (já populado com dados de exemplo)
├── RPG
├── Ação
├── Aventura
├── Esporte
└── Corrida

Jogos (já populado com dados de exemplo)
├── The Witcher 3 (RPG, 2015)
├── Elden Ring (RPG, 2022)
├── God of War (Aventura, 2018)
├── FIFA 24 (Esporte, 2023)
├── Forza Horizon 5 (Corrida, 2021)
└── Doom Eternal (Ação, 2020)

Listas (já populado com dados de exemplo)
├── Quero jogar
└── Favoritos
```

## 🎯 Critérios de Avaliação

### Funcionalidades Básicas (60%)
- [ ] CRUD completo funcionando
- [ ] Relacionamentos corretos
- [ ] Interface funcional

### Qualidade do Código (20%)
- [ ] Organização das pastas
- [ ] Nomes descritivos
- [ ] Comentários no código
- [ ] Tratamento de erros

### Interface e UX (10%)
- [ ] Design responsivo
- [ ] Navegação intuitiva
- [ ] Mensagens claras

### Funcionalidades Avançadas (10%)
- [ ] Validações
- [ ] Busca/filtros
- [ ] Funcionalidades extras implementadas

## 🚀 Próximos Desafios

1. **Desafio 1**: Implementar a gestão completa de jogos em listas
2. **Desafio 2**: Adicionar sistema de busca e filtros
3. **Desafio 3**: Criar sistema de usuários e autenticação
4. **Desafio 4**: Implementar upload de imagens
5. **Desafio 5**: Criar API REST

## 📝 Dicas para Desenvolvimento

- Sempre teste cada funcionalidade antes de continuar
- Faça commits frequentes no Git
- Documente as mudanças no código
- Mantenha a consistência no estilo de código
- Use nomes em português para interfaces (já que é para alunos brasileiros)

## 🔗 Recursos Úteis

- [Documentação Flask](https://flask.palletsprojects.com/)
- [Documentação SQLAlchemy](https://sqlalchemy.org/)
- [Bootstrap 5](https://getbootstrap.com/)
- [MySQL Documentation](https://dev.mysql.com/doc/)

---

**Lembre-se**: Este é um projeto de aprendizado! O importante é entender os conceitos e implementar passo a passo. Se tiver dúvidas, consulte o README.md ou pergunte ao professor.