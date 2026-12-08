\# ForgeServe



\*\*An AI-powered terminal command generation and verification system.\*\*



ForgeServe is a developer-focused AI project that generates terminal commands using a locally served fine-tuned Qwen model, evaluates them through an LLM-based critique system, and requires human approval before execution.



The goal is to make terminal command generation more structured, reviewable, and controlled.



\## Key Features



\- \*\*Local AI Command Generation:\*\* Uses a fine-tuned Qwen model for terminal command generation.

\- \*\*Command Critique:\*\* Uses GPT-OSS through the Groq API to review generated commands.

\- \*\*Self-Revision:\*\* If a command is rejected, the system gives the generation model one opportunity to revise it.

\- \*\*Human Approval:\*\* Commands require explicit human approval before execution.

\- \*\*Docker Sandbox Prototype:\*\* Includes an isolated Linux execution environment with resource restrictions and network isolation.

\- \*\*FastAPI Backend:\*\* Exposes API endpoints for interacting with the system.



\## Architecture



```text

&#x20;               User Request

&#x20;                    |

&#x20;                    v

&#x20;             FastAPI Backend

&#x20;                    |

&#x20;                    v

&#x20;             Orchestrator

&#x20;                    |

&#x20;                    v

&#x20;         Local Qwen Command Model

&#x20;                    |

&#x20;                    v

&#x20;             Generated Command

&#x20;                    |

&#x20;                    v

&#x20;            GPT-OSS Critique

&#x20;                    |

&#x20;             +------+------+

&#x20;             |             |

&#x20;          Approved       Rejected

&#x20;             |             |

&#x20;             |             v

&#x20;             |        Qwen Revision

&#x20;             |             |

&#x20;             |             v

&#x20;             |       Second Critique

&#x20;             |             |

&#x20;             +------+------+

&#x20;                    |

&#x20;                    v

&#x20;             Human Approval

&#x20;                    |

&#x20;                    v

&#x20;            Approval Required

```



\## Technology Stack



| Component | Technology |

|---|---|

| Backend | Python, FastAPI |

| Command Generation | Fine-tuned Qwen |

| Command Critique | GPT-OSS |

| LLM API | Groq API |

| Sandbox Prototype | Docker |

| API Documentation | Swagger UI |



\## Command Generation Workflow



1\. The user submits a natural-language terminal task.

2\. The local Qwen model generates a command.

3\. GPT-OSS reviews the generated command.

4\. If rejected, Qwen gets one revision attempt.

5\. The revised command is reviewed again.

6\. The workflow returns the command and its review status.

7\. Human approval is required before execution.



\## Docker Sandbox



ForgeServe includes a standalone Docker-based Linux sandbox prototype.



The sandbox is configured with restrictions such as:



\- Network isolation.

\- Memory and CPU limits.

\- Process limits.

\- Read-only container filesystem.

\- Dropped Linux capabilities.

\- Non-root execution.



The sandbox has been tested independently. \*\*It is not yet integrated into the command approval workflow.\*\*



Command execution is currently disabled in the application.



\## Project Status



<badge>Core MVP</badge>



Implemented:

\- Local Qwen-based command generation.

\- LLM-based command critique.

\- One-attempt command revision.

\- Human approval-required workflow.

\- FastAPI backend.

\- Standalone Docker sandbox prototype.



Not yet implemented:

\- Integration of Docker execution with the approval workflow.

\- End-to-end automated execution pipeline.



\## Getting Started



\### Prerequisites



\- Python 3.10+

\- Docker Desktop

\- Git

\- Groq API key

\- Locally available Qwen model



\### Clone the Repository



```bash

git clone https://github.com/RachitVig/ForgeServe.git

cd ForgeServe

```



\### Backend Setup



```bash

cd backend

python -m venv venv

```



Activate the virtual environment on Windows:



```cmd

venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



Configure the required environment variables using your local `.env` file. Refer to the project's configuration for the expected variable names.



\### Run the Backend



```bash

uvicorn app.main:app --reload

```



Open the API documentation:



```text

http://127.0.0.1:8000/docs

```



\## Important Notes



\- The critique model provides an additional review layer; it does not guarantee command safety.

\- Human approval is part of the intended workflow.

\- The Docker sandbox is currently a standalone prototype, not an integrated execution mechanism.

\- Never commit API keys, credentials, or `.env` files to the repository.



\## Future Improvements



\- Integrate the Docker sandbox with the approval workflow.

\- Improve command evaluation and verification.

\- Add automated testing for generated commands.

\- Expand supported terminal tasks and environments.



\---



\*\*ForgeServe — Generate. Critique. Revise. Approve.\*\*

