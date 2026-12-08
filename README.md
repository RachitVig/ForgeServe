# ForgeServe

**Generate. Critique. Revise. Approve.**

ForgeServe is an AI-powered terminal command generation and verification system designed to make command-line operations more structured, reviewable, and controlled.

It uses a locally served fine-tuned Qwen model to generate terminal commands and GPT-OSS through the Groq API to evaluate them. If a generated command is rejected, the system allows one revision attempt before returning the final review result.

Human approval is required before any command can be executed.

## 🚀 Key Features

- **Local AI Command Generation:** Generates terminal commands using a locally served fine-tuned Qwen model.
- **LLM-Based Command Critique:** Uses GPT-OSS through the Groq API to evaluate generated commands.
- **Self-Revision Mechanism:** Allows the generation model one opportunity to revise a rejected command.
- **Human-in-the-Loop Approval:** Requires explicit human approval before command execution.
- **Docker Sandbox Prototype:** Provides an isolated Linux execution environment with resource restrictions and network isolation.
- **FastAPI Backend:** Provides API endpoints for interacting with the command generation and review workflow.
- **Swagger UI:** Offers interactive API documentation for testing endpoints.

## 🏗️ System Architecture

```text
                 User Request
                      |
                      v
               FastAPI Backend
                      |
                      v
                 Orchestrator
                      |
                      v
            Local Qwen Command Model
                      |
                      v
              Generated Command
                      |
                      v
                GPT-OSS Critique
                      |
               +------+------+
               |             |
            Approved       Rejected
               |             |
               |             v
               |       Qwen Revision
               |             |
               |             v
               |      Second Critique
               |             |
               +------+------+
                      |
                      v
              Human Approval
                      |
                      v
              Approval Required
```

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Command Generation | Fine-tuned Qwen |
| Command Critique | GPT-OSS |
| LLM API Provider | Groq API |
| Sandbox Prototype | Docker |
| API Documentation | Swagger UI |

## ⚙️ Command Generation Workflow

ForgeServe follows a structured command generation and review process:

1. **User Request:** The user submits a natural-language request describing a terminal task.
2. **Command Generation:** The locally served Qwen model generates an appropriate terminal command.
3. **Command Critique:** GPT-OSS evaluates the generated command through the Groq API.
4. **Decision:** The critique system determines whether the generated command passes its review.
5. **Self-Revision:** If rejected, the Qwen model receives one opportunity to revise the command.
6. **Second Review:** The revised command is evaluated again by the critique model.
7. **Human Approval:** The final command is returned with its review status and requires explicit human approval before execution.

## 🐳 Docker Sandbox Prototype

ForgeServe includes a standalone Docker-based Linux sandbox prototype designed to provide an isolated environment for command execution.

The sandbox includes the following security restrictions:

- Network isolation.
- Memory and CPU resource limits.
- Process limits.
- Read-only container filesystem.
- Dropped Linux capabilities.
- Non-root user execution.

**Current limitation:** The Docker sandbox has been tested independently but is not yet integrated into the command approval workflow.

Command execution is currently disabled in the application.

## 📌 Project Status

**Current Stage: Core MVP**

### Implemented

- [x] Local Qwen-based command generation.
- [x] LLM-based command critique.
- [x] One-attempt command revision mechanism.
- [x] Human approval-required workflow.
- [x] FastAPI backend.
- [x] Standalone Docker sandbox prototype.

### Pending Development

- [ ] Integration of Docker sandbox with the approval workflow.
- [ ] End-to-end automated command execution pipeline.
- [ ] Expanded command verification and testing.
- [ ] Additional terminal environment support.

## 📥 Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.10 or later.
- Docker Desktop.
- Git.
- A valid Groq API key.
- A locally available Qwen model.

### 1. Clone the Repository

```bash
git clone https://github.com/RachitVig/ForgeServe.git

cd ForgeServe
```

### 2. Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**

```cmd
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Configure the required environment variables using your local `.env` file.

Refer to the project's configuration files for the expected variable names.

Make sure your Groq API key and local model configuration are correctly set.

### 6. Start the Backend

Run the FastAPI application:

```bash
uvicorn app.main:app --reload
```

### 7. Access API Documentation

Once the backend is running, open:

**Swagger UI:**

http://127.0.0.1:8000/docs

**Alternative API documentation:**

http://127.0.0.1:8000/redoc

## 🔒 Security Considerations

- Generated commands are reviewed before being presented for human approval.
- The critique model provides an additional review layer but does not guarantee command safety.
- Human approval is required as part of the intended workflow.
- The Docker sandbox is currently a standalone prototype and is not connected to the approval pipeline.
- Command execution is currently disabled.
- Never commit API keys, credentials, or `.env` files to the repository.

## 🔮 Future Improvements

- Integrate Docker sandbox execution with the human approval workflow.
- Implement stronger command validation and verification mechanisms.
- Introduce automated testing for generated terminal commands.
- Improve command critique and revision accuracy.
- Expand support for different terminal environments and operating systems.
- Develop a complete end-to-end command execution pipeline.

## 🎯 Project Objective

ForgeServe aims to explore how locally hosted language models and external LLM-based evaluation systems can work together to generate, review, and improve terminal commands while keeping human approval at the center of the workflow.

The project demonstrates an approach to controlled AI-assisted command-line automation.

---

**ForgeServe — Generate. Critique. Revise. Approve.**
