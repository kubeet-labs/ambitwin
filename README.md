<div align="center">
  <img src=".github/logo.png" alt="Ambitwin" width="480" />
</div>

# ambitwin-backend

The Ambitwin services, their shared contracts and their infrastructure: Rust, Go and Python services behind one edge, run with Docker Compose. The web app is in [ambitwin-frontend](https://github.com/kubeet-labs/ambitwin-frontend).

- [Requirements](#requirements)
- [Quick start](#quick-start)
- [Run the stack](#run-the-stack)
- [Addresses](#addresses)
- [Configuration](#configuration)
- [Develop](#develop)
- [Databases](#databases)
- [Kubernetes](#kubernetes)
- [Scripts](#scripts)
- [Repository layout](#repository-layout)
- [Troubleshooting](#troubleshooting)

## Requirements

Install these by hand:

| Tool | For |
|---|---|
| Docker, with the Compose and Buildx plugins | Running the stack and the integration tests |
| [just](https://just.systems) | Every command below |
| [mise](https://mise.jdx.dev) | Installs the pinned Node, Python, Rust, Go, moon, uv and istioctl (`.mise.toml`) |
| `openssl`, `git` | Generating local keys, cloning |

Your user must be able to run `docker ps` without `sudo`. On Linux: `sudo usermod -aG docker $USER`, then log out and back in. Members of that group are effectively root.

## Quick start

```bash
git clone https://github.com/kubeet-labs/ambitwin-backend.git
cd ambitwin-backend
just setup install    # tools and dependencies of every package
just stack dev        # writes .env, builds, starts everything with hot reload
```

The first run asks for two optional keys (press Enter to skip both) and compiles every service, so it takes several minutes. Later runs reuse the cache.

Then open http://localhost and:

1. Click **Login**, then **Register**, and create an account. None exists yet.
2. On the **Domains** page, create a domain. You become its administrator.

Stop with `Ctrl+C`, then `just stack down`.

## Run the stack

| Command | Does |
|---|---|
| `just stack dev` | Starts everything attached to the terminal, with hot reload |
| `just stack start` | Builds the production images and starts them in the background |
| `just stack release 0.3.5-alpha` | Starts a published release, no build |
| `just stack logs [service]` | Follows the logs of all services, or one |
| `just stack down` | Stops and removes the containers. Data stays in the volumes |
| `just stack env` | Only writes the missing values of `.env` |

`dev`, `start` and `release` take the same flags:

| Flag | Effect |
|---|---|
| `--no-agent` | Without the assistant, its database and Langfuse. The biggest saving in memory |
| `--no-metrics` | Without Prometheus and Grafana |
| `--no-simulators` | Without the simulated devices |
| `--no-devices` | Without `ap-collector` |
| `--build` | Rebuilds the images first |
| `--dry-run` | Prints the Docker command and stops |

A bare word leaves out every folder or service whose name contains it:

```bash
just stack dev --no-agent --no-metrics   # a light stack
just stack dev chat --dry-run            # check what "chat" would leave out
```

## Addresses

| What | Address | Login |
|---|---|---|
| App and every API | http://localhost | your account |
| Keycloak | http://localhost:8090 | `KEYCLOAK_ADMIN_USER` and `KEYCLOAK_ADMIN_PASSWORD` in `.env` |
| Langfuse (assistant traces) | http://localhost:3030 | `admin@ambitwin.local` / `langfuse-admin` |
| Grafana | http://localhost/grafana/ | `admin` / `admin` |
| Prometheus | http://localhost/prometheus/ | none |
| MongoDB pages, `dev` only | http://localhost/twin-db-gui/, and the same with `chat`, `notification`, `dashboard` | `admin` / `pass` |

Each service answers under its own prefix: `/gateway`, `/tenancy`, `/twin`, `/telemetry`, `/dashboard`, `/notification`, `/chat`, `/agent`, `/socket.io`. Without a session they answer `401`, except `/gateway`, `/agent` and the signed device routes of `/telemetry`. The routes are in `infra/Caddyfile`, the API specs in `schemas/openapi/`.

## Configuration

Everything is in `.env`, at the root. `just stack env` creates it and adds only what is missing, so your own values are never replaced. It is ignored by git.

Values you may want to set:

| Variable | Default | Meaning |
|---|---|---|
| `BACKEND_PORT` | `80` | Host port of the app |
| `DEV_URL` | `http://localhost` | Public address, without the port |
| `OPENROUTER_API_KEY` | empty | Key for the assistant. Empty: the rest works, the assistant's answers fail |
| `LLM_BASE_URL` | `https://openrouter.ai/api/v1` | Any OpenAI-compatible endpoint. The key must belong to it |
| `ANSWER_MODEL`, `EMBEDDING_MODEL` | `openai/gpt-4o-mini`, `openai/text-embedding-3-small` | Models of the assistant |
| `DOCS_REPO_TOKEN` | empty | Read-only token for the private docs the assistant searches. Empty: none are loaded |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | empty | "Continue with Google" on the login page |

The other values are generated secrets: database passwords, signing keys, Web Push keys. To replace one, delete its line and run `just stack env`. A database keeps the password it was created with, so change those only together with its volume.

- `secrets/gateway-dev-key.pem` signs the sessions. Deleting it signs everyone out.
- `TELEMETRY_DEVICE_MASTER_KEY` makes the key of every building's devices. Losing it locks them all out.
- More options of the assistant: [backend/agent/README.md](backend/agent/README.md#configuration).

## Develop

With `just stack dev` running, a saved source file is copied into its container, which restarts or recompiles. A change to a dependency file rebuilds the image. `sensor-simulator` is the exception: it needs `just stack dev --build`.

| Command | Does |
|---|---|
| `just test all` | Unit tests of every package. Needs nothing running |
| `just test affected` | Only the packages your branch changes |
| `just test telemetry` | One package |
| `just test telemetry-integration` | One service against real databases, in throwaway containers |
| `just test integration` | Several services together, in throwaway containers |
| `just lint all`, `just lint affected` | Linters and type checks |
| `just lint fix` | Fixes what can be fixed automatically |
| `just setup deps-check` | Checks that lockfiles match their manifests |
| `just setup audit` | Looks for known vulnerabilities in the dependencies |

`just` alone lists the groups, `just --list test` the commands of one group.

A single test, with the pinned tools:

```bash
cd backend/telemetry && mise exec -- cargo test --lib test_name
cd backend/tenancy && mise exec -- go test ./internal/service/... -run TestName -v
cd backend/agent && mise exec -- uv run pytest tests/unit/test_auth.py
```

To work on the web app against this stack, see the [frontend README](https://github.com/kubeet-labs/ambitwin-frontend#readme).

## Databases

Each service has its own. `just stack dev` publishes them on the host:

| Service | Database | Host port |
|---|---|---|
| `telemetry` | TimescaleDB | 5432 |
| `tenancy` | Postgres | 5433 |
| `registry` | Postgres | 5434 |
| `agent` | Postgres with pgvector | 5435 |
| `digital-twin` | MongoDB | 27017 |
| `notification` | MongoDB | 27019 |
| `dashboard` | MongoDB | 27020 |
| `chat` | MongoDB | 27021 |

Redis (6379) and Kafka (9092) are published too.

| Command, with the stack running | Deletes |
|---|---|
| `just db clear` | The data of `chat`, `digital-twin`, `notification` and `agent` |
| `just db clear-telemetry` | The data of `telemetry` |

To start again from nothing, accounts included: `docker compose -f compose.runtime.yml down --volumes`.

## Kubernetes

A local cluster, with [k3d](https://k3d.io) and `kubectl` installed by hand. It takes ports 80 and 443, so stop the Compose stack first.

```bash
just k8s hosts     # prints the line to add to /etc/hosts
just k8s setup     # cluster, Istio, secrets from .env, manifests
just k8s status
```

Then open http://ambitwin.local. Keycloak is not deployed there, so sign-in needs one the cluster can reach. `just --list k8s` shows the rest: logs, restart, stop, delete.

## Scripts

You rarely call these yourself: `just` does.

| Path | Does |
|---|---|
| `scripts/env/*.sh` | Each writes one group of missing values into `.env`. `ENV_FILE=path` writes to another file |
| `scripts/compose/compose-run.py` | Behind `just stack`: lists the kept services in `compose.runtime.yml` and runs Docker Compose on it |
| `scripts/compose-integration-tests.sh` | Starts a service's throwaway test stack and removes it afterwards |
| `scripts/rust-integration-tests.sh` | Runs the `tests/` of a Rust service, inside that stack |
| `scripts/check-workflow-registry.py` | Checks the GitHub workflows. Part of `just lint` |
| `backend/agent/scripts/ingest-docs.py` | Behind `just agent ingest`: loads the docs into the assistant |

## Repository layout

| Path | Contains |
|---|---|
| `backend/` | One folder per service, plus `libs/` (shared code) and `acceptance/` (tests across services) |
| `devices/` | `ap-collector`, which reads real routers, and the simulated devices |
| `schemas/` | Every shape that crosses a service boundary, with its fixtures and API specs |
| `infra/` | Edge, Keycloak realm, Kubernetes manifests, Prometheus and Grafana |
| `just/`, `scripts/`, `.moon/` | The commands and how they run |

[agent](backend/agent/README.md) and [chat](backend/chat/README.md) have their own README.

## Troubleshooting

| You see | Do |
|---|---|
| `permission denied` on `/var/run/docker.sock` | Add your user to the `docker` group and log in again |
| `port is already allocated` | Free the port, or set `BACKEND_PORT` if it is 80 |
| `502` from http://localhost | The service is still compiling, or crashed: `just stack logs <service>` |
| `compose.runtime.yml not found` | Start the stack with `just stack dev` first |
| A variable is reported as not set | Your `.env` is older than the variable: `just stack env` |
| A left-out service starts anyway | The word matched nothing: check it with `--dry-run` |

## More

- Architecture and design: the [developer guide](https://tech-docs-ambitwin.kubeet.dev), for members of `kubeet-labs`.
- Contributions: [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).
- License: source-available, not open source. You may read the code; running it or reusing it needs permission. See [LICENSE](LICENSE), or write to nick.ghignatti@gmail.com.
