#  **Jenkins** - Installation and Setup Guide (Beginner Friendly)

## What is Jenkins?

Jenkins is an open-source automation server used to build, test, and deploy software using CI/CD pipelines.

---

## Option 1: Run Jenkins Using Docker (Recommended)

### Prerequisites

* Docker installed
* Internet connection
* GitHub account (for pipelines)

### Step 1: Pull Jenkins Docker Image

```bash
docker pull jenkins/jenkins:lts
```

### Step 2: Run Jenkins Container

```bash
docker run -d \
  --name jenkins \
  -p 8080:8080 -p 50000:50000 \
  -v jenkins_home:/var/jenkins_home \
  jenkins/jenkins:lts
```

### Step 3: Open Jenkins in Browser

```
http://localhost:8080
```

Or for EC2/cloud:

```
http://<your-ec2-public-ip>:8080
```

### Step 4: Get Admin Password

```bash
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Paste this password in the Jenkins browser prompt.

### Step 5: Install Suggested Plugins

* Click "Install suggested plugins"
* Wait for it to finish

### Step 6: Create Admin User

* Choose your username, password, and email

### Step 7: Jenkins is Ready

* Dashboard will appear

### Step 8: Create First Pipeline Job

1. Click "New Item"
2. Name: `flask-cicd`, Type: **Pipeline**
3. Scroll to **Pipeline Script** and paste:

```groovy
pipeline {
    agent any
    stages {
        stage('Hello') {
            steps {
                echo 'Welcome to Jenkins CI/CD!'
            }
        }
    }
}
```

4. Save > Build Now > Check Console Output

---

## Option 2: Install Jenkins on Linux (e.g., Ubuntu EC2)

### Step 1: Connect to EC2

```bash
ssh -i <your-key.pem> ubuntu@<your-ec2-public-ip>
```

### Step 2: Install Java

```bash
sudo apt update
sudo apt install openjdk-11-jdk -y
```

### Step 3: Add Jenkins Repository

```bash
wget -q -O - https://pkg.jenkins.io/debian-stable/jenkins.io.key | sudo tee \
/usr/share/keyrings/jenkins-keyring.asc > /dev/null

echo deb [signed-by=/usr/share/keyrings/jenkins-keyring.asc] \
https://pkg.jenkins.io/debian-stable binary/ | sudo tee \
/etc/apt/sources.list.d/jenkins.list > /dev/null
```

### Step 4: Install Jenkins

```bash
sudo apt update
sudo apt install jenkins -y
```

### Step 5: Start Jenkins

```bash
sudo systemctl start jenkins
sudo systemctl enable jenkins
```

### Step 6: Get Admin Password

```bash
sudo cat /var/lib/jenkins/secrets/initialAdminPassword
```

### Step 7: Open Jenkins

```
http://<your-ec2-public-ip>:8080
```

Follow setup steps same as Docker method.

---

## Optional: Enable Docker inside Jenkins

```bash
sudo usermod -aG docker jenkins
sudo systemctl restart docker
sudo systemctl restart jenkins
```

---

## Summary Table

| Item           | Value                                                    |
| -------------- | -------------------------------------------------------- |
| Jenkins URL    | [http://localhost:8080](http://localhost:8080) or EC2 IP |
| Default Port   | 8080                                                     |
| Admin Password | Retrieved from file or container                         |
| Username       | Created during setup                                     |
| Jenkinsfile    | Used for pipeline jobs                                   |

---

Jenkins is now ready to be used for CI/CD automation!

## Starting an Existing Jenkins Container After Reboot (Ubuntu + Docker)

If user already created a Jenkins container and wants to restart it after booting into Ubuntu, follow the steps below:

---

### Option 1: Start the Existing Jenkins Container
If the container named `jenkins` already exists and was just stopped or inactive:

```bash
docker start jenkins
```

This will start the Jenkins container without creating a new one.

---

### Option 2: Check All Containers (Including Stopped Ones)
To list all containers (running and stopped):

```bash
docker ps -a
```

From the output, you can choose what to do:
- **Start**: `docker start jenkins`
- **Stop**: `docker stop jenkins`
- **Remove**: `docker rm jenkins`

---

### Option 3: Remove Old Container and Create a New One
If you want to delete the existing container and create a fresh one:

```bash
docker rm jenkins
```

Then create a new one:

```bash
docker run -d \
  --name jenkins \
  -p 8080:8080 -p 50000:50000 \
  -v jenkins_home:/var/jenkins_home \
  jenkins/jenkins:lts
```

---

### Option 4: Run a New Jenkins Instance with a Different Name
If user wants to keep the old container but run a separate one:

```bash
docker run -d \
  --name jenkins2 \
  -p 8081:8080 -p 50001:50000 \
  -v jenkins2_home:/var/jenkins_home \
  jenkins/jenkins:lts
```

>  **Tip:** Use different ports (like `8081`, `50001`) to avoid conflicts with the existing Jenkins container.

---

### Want to Keep Your Jenkins Data?
If user's `jenkins_home` volume has important data, **do not remove the volume** unless you have backed it up:

```bash
docker volume ls
```
Check and confirm if the data is there before deleting any containers.

---

