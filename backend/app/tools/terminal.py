
import asyncio
import os
import subprocess
from pathlib import Path


WORKSPACE = Path(
    os.getenv(
        "FORGESERVE_WORKSPACE",
        r"D:\ForgeServe\workspace"
    )
).resolve()

DOCKER_IMAGE = "ubuntu:24.04"

TIMEOUT = 15
MAX_OUTPUT = 10000
MAX_COMMAND_LENGTH = 2000


def _run_command(command: str):

    docker_args = [
        "docker",
        "run",
        "--rm",

        # Network isolation
        "--network", "none",

        # Resource limits
        "--memory", "256m",
        "--cpus", "0.5",
        "--pids-limit", "64",

        # Container security
        "--read-only",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges:true",
        "--user", "1000:1000",

        # Temporary writable directory
        "--tmpfs", "/tmp:rw,noexec,nosuid,size=64m",

        # Only mount the dedicated workspace
        "--mount",
        f"type=bind,source={WORKSPACE},target=/workspace",

        "--workdir", "/workspace",

        DOCKER_IMAGE,

        "bash", "-lc", command
    ]

    result = subprocess.run(
        docker_args,
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
        encoding="utf-8",
        errors="replace"
    )

    output = (result.stdout or "") + (result.stderr or "")

    return {
        "success": result.returncode == 0,
        "return_code": result.returncode,
        "output": output[:MAX_OUTPUT],
        "working_directory": "/workspace",
        "execution_environment": "docker-linux"
    }


async def execute_command(command: str):

    if not command or not command.strip():
        return {
            "success": False,
            "error_type": "ValidationError",
            "output": "Empty command"
        }

    if len(command) > MAX_COMMAND_LENGTH:
        return {
            "success": False,
            "error_type": "ValidationError",
            "output": "Command too long"
        }

    if not WORKSPACE.is_dir():
        return {
            "success": False,
            "error_type": "WorkspaceError",
            "output": "Workspace directory does not exist"
        }

    try:
        return await asyncio.to_thread(
            _run_command,
            command
        )

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error_type": "TimeoutError",
            "output": f"Command exceeded {TIMEOUT} seconds"
        }

    except FileNotFoundError:
        return {
            "success": False,
            "error_type": "DockerError",
            "output": "Docker executable not found"
        }

    except Exception as error:
        return {
            "success": False,
            "error_type": type(error).__name__,
            "output": str(error)
        }
