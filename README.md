# Jenkins CI/CD Pipeline Project

## Project Overview
This project demonstrates Continuous Integration and Continuous Deployment (CI/CD) using Jenkins, GitHub, and Python.

The Jenkins pipeline automatically retrieves application source code from GitHub, builds the application, runs automated unit tests, and simulates deployment.

## Technologies Used
- Jenkins
- Git and GitHub
- Ubuntu / WSL
- Python 3
- Declarative Jenkins Pipeline

## Pipeline Stages

### Build
- Compiles Python source code.
- Executes the application.

### Test
- Runs automated unit tests using Python unittest.

### Deploy
- Copies the application into a deployment directory.
- Simulates a successful deployment.

## Project Structure

```text
jenkins-cicd-project/
├── app.py
├── test_app.py
├── Jenkinsfile
└── README.md
```

## Installation and Setup
1. Installed Ubuntu using WSL.
2. Installed Java 21.
3. Installed Jenkins.
4. Started Jenkins on port 8080.
5. Created a GitHub repository.
6. Connected Jenkins to GitHub.
7. Created a Jenkins Pipeline job.
8. Configured Pipeline script from SCM.
9. Executed Build, Test, and Deploy stages.

## Validation
The pipeline was executed successfully through Jenkins.

- Build: Successful
- Test: Successful
- Deploy: Successful

## Challenges Encountered
Document any installation issues, errors, or troubleshooting steps encountered during the project.

## Screenshots
Screenshots of the Jenkins dashboard, pipeline execution, console output, and GitHub repository will be added here.

## Conclusion
This project demonstrates how Jenkins can automate software building, testing, and deployment as part of a CI/CD workflow.
