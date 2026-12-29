# Will Jenkins remember a job after the container changes?

[![CI](https://github.com/rubak714/Jenkins-Installation/actions/workflows/ci.yml/badge.svg)](https://github.com/rubak714/Jenkins-Installation/actions/workflows/ci.yml)

Jenkins runs build steps for a project. In this beginner lab Docker runs Jenkins
on your own machine. A named volume keeps its files when Docker replaces the container.

## How I would explain it to a 10-year-old

Imagine building a new desk. If your notebook is in a separate drawer, you
can move it to the new desk and keep every page. The container is the desk.
The Docker volume is the drawer where Jenkins keeps its work.

## What runs where

| Part | Purpose |
| --- | --- |
| [Compose file](compose.yaml) | Start Jenkins LTS on the local loopback address, port 8080. |
| [Readiness check](check.py) | Wait for a successful login page with a Jenkins response header. |
| [Example job](Jenkinsfile) | Print one message without a build agent. |
| [CI workflow](.github/workflows/ci.yml) | Recreate a disposable Jenkins container and confirm a marker survives. |

## Start the lab

Use a fresh project folder with Docker Compose v2 and Python 3. Run these commands
from the repository root. The first start downloads the Jenkins image.

```sh
docker compose config --quiet
docker compose up -d
python check.py
```

On Linux use `python3` if needed. Open [Jenkins](http://127.0.0.1:8080).
For the first unlock, read the initial password **privately** in your own terminal.
Never put the password, startup logs or setup screen in a screenshot or Git commit.

```sh
docker compose exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Complete the setup wizard, install suggested plugins and create your own admin account.
Choose **New Item**, name it `first-build`, select **Pipeline**, paste the
[Jenkinsfile](Jenkinsfile) into the Pipeline script box, save and select **Build Now**.
Check the console for `My first Jenkins job ran.`

## Proof and what is left

[GitHub Actions started Jenkins twice](https://github.com/rubak714/Jenkins-Installation/actions/runs/52510557537)
and found the same marker file after replacing the container. That shows the
volume kept the file. The next step is to complete the setup wizard yourself,
run the sample job and check whether its build history survives the same change.

## Personal exercise for Rubaiya

Save a cropped screenshot of the job name and successful build number. Then run the
following commands in the same folder and check whether your job and build number remain.

```sh
docker compose up -d --force-recreate
python check.py
```

Explain what is stored in the container and what is stored in the volume.
When finished, `docker compose down` stops the lab and retains the named volume.
Avoid the volume removal flag if you need to keep your jobs.

## Evidence and limits

Run `python -m unittest -v` for three checks covering a Jenkins response, another
web server and a refused connection. The CI badge links to the real Compose run.
The marker proves that a file survives recreation. It does not show a manual login,
a completed setup wizard or a Jenkins build. Keep your own evidence separate.

## Troubleshooting

| Symptom | First check |
| --- | --- |
| Port 8080 is busy | Use `docker compose ps` and identify the existing service before starting a second one. |
| Readiness times out | Check the container status and allow time for startup. Inspect logs privately. |
| Job appears missing | Verify that you used the same Compose project and volume. |
| Pipeline is absent from New Item | Check that the Pipeline plugin is installed. |

The controller has no host Docker socket. For a next step, the
[Flask pipeline](https://github.com/rubak714/Flask_App_with_Docker_Jenkins)
uses a separate trusted agent for Docker builds.

## Project ownership

Rubaiya Kabir Pranti is the sole human project lead, responsible for decisions and analysis.
The original project credited GPT-4. The earlier [NYC Taxi Dashboard](https://github.com/rubak714/nyc-taxi-dashboard)
README, drafted with Claude, inspired the plain-language explanations and evidence sections here.
OpenAI Codex assisted with these lab changes, tests and documentation.
Automated checks and personal demonstrations are listed separately.
