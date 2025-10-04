# API de Busca de Celulares 📱

By Lucas Kauã

Essa API permite buscar informações de celulares a partir de um banco de dados phones.json. Você pode pesquisar por modelo ou por marca, retornando listas ou itens únicos.

---

## Requisitos

Antes de instalar, você precisa ter instalado:

- Python 3
- Git
- Pip
- Editor de texto ou IDE de sua preferência (opcional)

---

## Instalação

1. Clone o repositório:
```Bash
git clone https://github.com/lukscode-py/nex-phones-api.git
```
2. Entre no diretório do projeto:
```Bash
cd nex-phones-api
```
3. Instale as dependências:
```Bash
pip install -r requirements.txt
```
> Certifique-se de ter o arquivo requirements.txt no diretório. Se não houver, você pode criar com:
> pip freeze > requirements.txt

4. Execute o servidor:
```Bash
python server.py
```
Por padrão, o Flask roda em: http://127.0.0.1:5000

---

## Manual das Rotas da API

### Buscar modelo

Rota: /api/search/model
Método: GET

Parâmetros de Query:
- modelo: Sim - Nome ou parte do modelo do celular
- tipo: Opcional - list para retornar lista completa ou unic para retorno único

Exemplos:
```Rotas exemplos
/api/search/model?modelo=poco&tipo=list
/api/search/model?modelo=poco&tipo=unic
```
Retorno: JSON com os dados do modelo ou lista de modelos.

---

### Buscar marca

Rota: /api/search/marca
Método: GET

Parâmetros de Query:
- marca: Sim - Nome da marca do celular

Exemplo:
```Rota
/api/search/marca?marca=xiaomi
```
Retorno: JSON com lista de marcas que correspondem ao nome informado.

---

## Estrutura do Projeto

.
├── server.py          # Arquivo principal que inicia o servidor Flask ou FastAPI
├── database/
│   └── phones.json    # Banco de dados em JSON, separado em pasta para organização
├── requirements.txt   # Lista de dependências do Python (Flask, etc.)
└── README.md          # Documentação do projeto

---

## Créditos

Desenvolvido por Lucas Kauã
GitHub: [Luks Code](https://github.com/lukscode-py)

---

## Observações

- Certifique-se de que o JSON de dados (phones.json) está no diretório correto.
- As rotas retornam sempre JSON.
- Para qualquer problema, rode o servidor em modo debug para ver erros:
```Python
python server.py
```