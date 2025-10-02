Este projeto implementa uma API utilizando **Python 3.13** e **FastAPI**.

---

## 🚀 Como rodar o projeto localmente

1. Clonar o repositório
```bash
git clone https://github.com/<seu-usuario>/<nome-do-projeto>.git
cd <nome-do-projeto>
```

2. Criar e ativar o ambiente virtual  
No **Git Bash (Windows)**:
```bash
python -m venv .venv
source .venv/Scripts/activate
```

3. Instalar dependências
```bash
pip install -r requirements.txt
```

4. Rodar a API
```bash
uvicorn app.main:app --reload
```

A API estará disponível em:  
👉 http://127.0.0.1:8000/docs

🧪 Executando os testes
```bash
pytest -q
```

## 📌 Endpoints principais

- **POST /reset**  
  Reseta o estado da aplicação.  
  Resposta: 200 OK (texto "OK")

- **GET /balance?account_id=ID**  
  Retorna o saldo da conta.  
  200 → "saldo"  
  404 → "0"

- **POST /event**  
  Permite depositar, sacar e transferir valores.  
  Exemplo:
  ```json
  {
    "type": "deposit",
    "destination": "100",
    "amount": 10
  }
  ```

## 📂 Estrutura do projeto

<nome-do-projeto>/  
├── app/  
│   ├── main.py  
│   ├── service.py  
│   ├── storage.py  
│   └── schemas.py  
├── tests/  
│   └── test_api.py  
├── requirements.txt  
├── README.md  
└── .gitignore  

## 👩‍💻 Tecnologias usadas

- Python 3.13
- FastAPI
- Uvicorn
- Pytest

## ✨ Autor

Desenvolvido por Emanuelle Oliveira