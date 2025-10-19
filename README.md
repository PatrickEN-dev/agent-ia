# Agent-IA com RAG 🤖

Um projeto de agente de inteligência artificial utilizando técnicas de Retrieval-Augmented Generation (RAG) desenvolvido em Python.

## 📋 Descrição

Este projeto implementa um agente de IA capaz de responder perguntas utilizando conhecimento específico através da técnica RAG (Retrieval-Augmented Generation). O sistema combina a capacidade de busca em documentos com a geração de respostas por modelos de linguagem.

## 🚀 Características

- **RAG (Retrieval-Augmented Generation)**: Busca informações relevantes em uma base de conhecimento
- **LangChain**: Framework para desenvolvimento de aplicações com LLMs
- **Chroma**: Banco de dados vetorial para armazenamento e busca semântica
- **OpenAI Integration**: Integração com modelos da OpenAI
- **Python-dotenv**: Gerenciamento seguro de variáveis de ambiente

## 📦 Dependências

- `python-dotenv` - Gerenciamento de variáveis de ambiente
- `langchain` - Framework principal para LLMs
- `langchain-openai` - Integração com modelos OpenAI
- `langchain-community` - Extensões da comunidade LangChain
- `langchain-chroma` - Integração com Chroma vector database

## 🛠️ Configuração do Ambiente

### 1. Clone o repositório

```bash
git clone <url-do-repositorio>
cd agent-ia
```

### 2. Criação do Ambiente Virtual

#### Windows (PowerShell)

```powershell
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
.\.venv\Scripts\Activate.ps1
```

#### Windows (Command Prompt)

```cmd
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
.venv\Scripts\activate.bat
```

#### Linux/macOS

```bash
# Criar ambiente virtual
python3 -m venv .venv

# Ativar ambiente virtual
source .venv/bin/activate
```

### 3. Instalação das Dependências

Com o ambiente virtual ativado, instale as dependências:

```bash
pip install -r requirements.txt
```

### 4. Configuração das Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto:

```bash
# Windows
copy .env.example .env

# Linux/macOS
cp .env.example .env
```

Edite o arquivo `.env` e adicione suas chaves de API:

```env
OPENAI_API_KEY=sua_chave_da_openai_aqui
# Adicione outras variáveis conforme necessário
```

## 🏃‍♂️ Como Executar

### 1. Verificar se o ambiente virtual está ativo

Você deve ver `(.venv)` no início do seu prompt quando o ambiente estiver ativo.

### 2. Criar/Popular o banco de dados (se necessário)

```bash
python create_db.py
```

### 3. Executar a aplicação principal

```bash
python main.py
```

## 📁 Estrutura do Projeto

```
agent-ia/
├── .venv/                 # Ambiente virtual (criado automaticamente)
├── base/                  # Arquivos base/configurações
├── .env                   # Variáveis de ambiente (criar manualmente)
├── .env.example          # Exemplo de variáveis de ambiente
├── .gitignore            # Arquivos ignorados pelo Git
├── create_db.py          # Script para criação/população do banco de dados
├── main.py               # Arquivo principal da aplicação
├── requirements.txt      # Dependências do projeto
└── README.md            # Este arquivo
```

## 🔧 Comandos Úteis

### Verificar instalação das dependências

```bash
pip list
```

### Atualizar dependências

```bash
pip install --upgrade -r requirements.txt
```

### Desativar ambiente virtual

```bash
deactivate
```

### Gerar novo requirements.txt

```bash
pip freeze > requirements.txt
```

## 🔐 Segurança

- **Nunca** commite o arquivo `.env` com suas chaves de API
- Mantenha suas chaves de API seguras e não as compartilhe
- Use o arquivo `.env.example` como template

## 🐛 Solução de Problemas

### Erro de permissão no PowerShell (Windows)

Se receber erro ao ativar o ambiente virtual no PowerShell:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Python não encontrado

Certifique-se de que o Python está instalado e no PATH:

```bash
python --version
# ou
python3 --version
```

### Problemas com dependências

Tente atualizar o pip:

```bash
python -m pip install --upgrade pip
```

## 📝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença [MIT](LICENSE).

## 🤝 Suporte

Se você encontrar algum problema ou tiver dúvidas, abra uma [issue](../../issues) no repositório.

---

**Desenvolvido com ❤️ usando Python e LangChain**
