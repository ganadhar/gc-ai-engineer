# 🤖 AI Engineering @ TDAI

Welcome to the **AI Engineering Course Repository** for TDAI! This repo is your hands-on playground for learning how to build, deploy, and experiment with real-world AI systems. Each week, you'll find new exercises and code samples that match the lessons in your AI engineering journey.

---

## 🚀 What is this repo?

This repository contains:

- **Weekly exercises**: Practical coding tasks and projects, organized by week.
- **Starter code**: Templates and examples to help you get started fast.
- **Resources**: Tips, best practices, and links for further learning.

Whether you're new to Python or just starting with AI, this repo is designed to make your learning experience fun, interactive, and industry-relevant!

---

## 🗂️ Structure

- `Week1/`, `Week2/`, ...: Each folder contains exercises and code for that week's lesson.
- `.env.example`: Template for your environment variables (never share your real API keys!).
- `README.md`: This guide.

---

## 🛠️ Getting Started: Local Setup

### 1. Clone the repository

Open a terminal (Command Prompt, PowerShell, or Terminal on Mac/Linux) and run:

```sh
git clone https://github.com/TDAI-admin/AI-Engineering-TDAI.git
```

### 2. Change into the project directory

```sh
cd AI-Engineering-TDAI
```

### 3. (Optional but recommended) List files and folders

```sh
ls        # On Mac/Linux/PowerShell
dir       # On Windows Command Prompt
```

---


## 🐍 Setting Up Python & Virtual Environments

### What is a virtual environment?

A **virtual environment** is like a mini Python installation just for your project. It keeps your project’s packages and dependencies separate from other projects and your system Python. This helps avoid version conflicts and makes your code more portable and reproducible.

**Why use one?**
- Keeps your project isolated from other Python projects
- Lets you experiment safely without breaking your main Python setup
- Makes it easy to share your project with others (just share your requirements!)

### How to create and use a virtual environment (Windows example)

1. **Create a virtual environment:**
	```powershell
	python -m venv .venv
	```
	This creates a folder called `.venv` with a fresh Python setup inside.

2. **Activate the virtual environment:**
	```powershell
	.venv\Scripts\activate
	```
	You should see `(.venv)` at the start of your terminal prompt. This means you’re now using the isolated Python environment.

3. **Upgrade pip (recommended):**
	```powershell
	python -m pip install --upgrade pip
	```


4. **Install all required packages at once:**
	This project includes a `requirements.txt` file listing all the packages you need. To install everything in one go, run:
	```powershell
	pip install -r requirements.txt
	```
	This will install `openai`, `python-dotenv`, and any other dependencies needed for the course exercises.

5. **Deactivate the virtual environment:**
	When you’re done, just type:
	```powershell
	deactivate
	```

**Tip:** Always activate your virtual environment before running your scripts!

---

## 🔑 Configure Your Environment Variables

1. Copy `.env.example` to `.env`:
	 - You can do this in Explorer or with:
		 ```powershell
		 copy .env.example .env
		 ```
2. Open `.env` and fill in your Azure OpenAI details (endpoint, deployment name, API key).

---

## ▶️ Running the Code

Make sure your virtual environment is activated!

```powershell
python Week1/ex1_simple_api_call.py
```

---

## 💡 Tips for Beginners

- Always activate your virtual environment before running scripts: `.venv\Scripts\activate`
- To deactivate: just type `deactivate`
- If you get stuck, check the comments in the code or ask your instructor!

---

## 🌟 Why AI Engineering?

AI engineering is about building real, production-ready AI systems—not just playing with models! Here, you'll learn how to:

- Connect to cloud AI services (like Azure OpenAI)
- Manage secrets and environment variables securely
- Write code that is reusable, readable, and robust
- Work with real-world data and APIs

Get ready to build the future. Happy coding! 🚀
