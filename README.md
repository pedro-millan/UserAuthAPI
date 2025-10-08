# 🧠 Mini API con FastAPI

Este proyecto es una **API REST básica** que creé usando por primera vez FastApi y Pydantic, desarrollada como práctica inicial para comprender cómo funcionan los **endpoints**, las **respuestas JSON** y el **servidor Uvicorn** en un entorno local.

---

## ⚙️ Requisitos previos

- Python **3.10+**
- `pip` actualizado
- Editor de código (yo usé VS Code, mi preferido hasta el momento)

---

## 🧱 Instalación y ejecución

### 1️⃣ Clonar el repositorio
git clone https://github.com/pedro-millan/UserAuthAPI userauthapi
cd userauthapi

2️⃣ Crear un entorno virtual
python3 -m venv .venv

3️⃣ Activar el entorno
# En Mac / Linux
source .venv/bin/activate

# En Windows
.venv\Scripts\activate

4️⃣ Instalar dependencias
pip install -r requirements.txt

▶️ Ejecutar el servidor
uvicorn app.main:app --reload

Esto levantará el servidor en:

📍 http://127.0.0.1:8000

Y podrás ver la documentación interactiva generada automáticamente por FastAPI en:

📘 http://127.0.0.1:8000/docs

🔍 Endpoints disponibles
Método	Ruta	        Descripción
GET	/	        Devuelve un mensaje de bienvenida
GET	/usuarios	Devuelve una lista de usuarios de ejemplo

Ejemplo de respuesta:

[
  {"id": 1, "username": "Ana"},
  {"id": 2, "username": "Luis"}
]

🧩 Estructura del proyecto

userauthapi/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── README.md
└── requirements.txt

💬 Notas
Este mini-proyecto lo desarrollé como práctica introductoria antes de crear una API más completa con autenticación, base de datos y conexión a un frontend.

Ha sido clave para aprender:

Qué es un endpoint y cómo se declara con @app.get()

Cómo devolver datos JSON desde FastAPI

Cómo levantar un servidor local con uvicorn

🧠 Autor
Pedro P. Millán
📎 https://www.linkedin.com/in/pedro-pablo-millán-mompó-499a36377/