
# Installation

## 1. Install uv

It manages Python versions, virtual environments and dependencies in one fast tool, with a lockfile so everyone gets the same setup.

### macOS (Terminal)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# or, with Homebrew
brew install uv
```

### Linux (Terminal)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# if curl is missing
wget -qO- https://astral.sh/uv/install.sh | sh
```

### Windows (PowerShell)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# or, with WinGet
winget install --id=astral-sh.uv -e
```

Open a new terminal, then check:
```bash
uv --version
```

## 2. Install Python
It has a mature AI and computer vision ecosystem, which suits a multimodal, multi-agent project like yours.

The easiest way on all three systems is through uv:
```bash
uv python install 3.14
uv python list
```

Optional system-wide install:

| OS | Command |
|---|---|
| macOS | `brew install python@3.14` |
| Ubuntu/Debian | `sudo apt update && sudo apt install python3 python3-venv` (distro's version) |
| Windows | `winget install -e --id Python.Python.3.14` |

## 3. Install Docker

It builds async APIs with automatic data validation and interactive docs from ordinary Python type hints.

### macOS
```bash
brew install --cask docker-desktop
open -a Docker
```

### Windows (PowerShell as Administrator)
```powershell
wsl --install
# restart the computer, then
winget install -e --id Docker.DockerDesktop
```
Start Docker Desktop from the Start menu.

### Linux (Ubuntu)
```bash
# Remove conflicting packages
sudo apt remove $(dpkg --get-selections docker.io docker-compose docker-compose-v2 docker-doc docker-buildx podman-docker containerd runc | cut -f1)

# Add Docker's GPG key
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Add the repository
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# Install
sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Optional, to run Docker without `sudo` (this grants root-level access):
```bash
sudo usermod -aG docker $USER
# log out and back in
```

For other distributions, see https://docs.docker.com/engine/install/

### Verify
```bash
docker --version
docker compose version
docker run hello-world   # use sudo on Linux if you skipped the group step
```

## Official documentation
- uv: https://docs.astral.sh/uv/
- uv with FastAPI: https://docs.astral.sh/uv/guides/integration/fastapi/
- FastAPI: https://fastapi.tiangolo.com/
- Python: https://docs.python.org/3/
- Docker: https://docs.docker.com/
