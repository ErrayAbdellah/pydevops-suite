# 🐍 PyDevOps Suite

**PyDevOps Suite** is a complete **DevOps monitoring and automation platform** developed in **Python**.  
This project was created as part of the **Simplon Maghreb DevOps training program**.

---

## 🎯 Project Goals

- Monitor an infrastructure by collecting system metrics (**CPU**, **RAM**, **Disk**).  
- Manage servers through an **Object-Oriented architecture**.  
- Automate deployments using a simple **pipeline**.  
- Expose functionalities through a **RESTful API** built with **FastAPI**.

---

## 🚀 Installation

To install and set up the project, follow these steps:

### 1. Clone the repository

```bash
git clone <repo-url>
cd pydevops-suite
````

### 2. Run the automatic setup script

This script will create a **virtual environment (venv)** and install all the dependencies listed in `requirements.txt`.

```bash
python scripts/setup_env.py
```

### 3. Activate the virtual environment

#### On Windows:

```bash
.\venv\Scripts\activate
```

#### On Linux/macOS:

```bash
source venv/bin/activate
```

---

## 🛠️ Usage

### 1. Run Unit Tests

To verify that everything is working correctly, you can run the unit test suite.
The **code coverage report** will be displayed in the terminal.

```bash
python scripts/run_tests.py
```

### 2. Start the REST API

The core of the project is the **FastAPI** API. To start it, use the following command:

```bash
uvicorn pydevops.api.main:app --reload
```

The server will be accessible at:
👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 📖 API Documentation

Once the API is running, you can access the interactive documentation (**Swagger UI**)
to view and test all endpoints directly from your browser.

📘 **Documentation UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

### 🧩 Main Endpoints

| Method | URL       | Description                                 |
| ------ | --------- | ------------------------------------------- |
| GET    | `/`       | Displays a welcome message.                 |
| GET    | `/status` | Retrieves the current system metrics.       |
| POST   | `/deploy` | Triggers the simulated deployment pipeline. |

---

### 💻 Example with cURL

You can also interact with the API via the command line using **curl**.

#### Get the system status:

```bash
curl -X GET http://127.0.0.1:8000/status
```

#### Trigger a deployment:

```bash
curl -X POST http://127.0.0.1:8000/deploy
```

---

## 🧠 About

This project was developed following the **Python consolidation project brief**
of the **Simplon Maghreb DevOps training program**.


