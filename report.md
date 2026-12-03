# University Web Project
## Cloud Computing and Deployment

**Project:** University Website for UMBB  
**Technologies:** Python, Flask, PostgreSQL, Docker, Ubuntu, VirtualBox, Render  
**Academic Year:** 2026–2027

---

# 1. Introduction

Cloud computing has become an important technology in modern information systems. It allows applications and services to be deployed, accessed, and managed through internet-based infrastructure.

The objective of this project is to design, develop, and deploy a dynamic university website for UMBB. The website provides university information and announcements through a simple web interface.

The application includes an administration interface that allows authorized administrators to manage announcements. These operations include creating, displaying, updating, and deleting announcements.

The project also explores two different cloud deployment approaches: Infrastructure as a Service (IaaS) and Platform as a Service (PaaS).

The IaaS approach is implemented using an Ubuntu virtual machine in VirtualBox, while the PaaS approach uses Render to host the web application and its PostgreSQL database.

# 2. Project Objectives

The main objectives of this project are:

- Develop a dynamic university website.
- Configure and manage an Ubuntu virtual machine.
- Understand virtual networking and connectivity.
- Deploy a Flask application and PostgreSQL database using Docker.
- Configure persistent database storage.
- Deploy the application on a public cloud platform.
- Test the application's main functionalities.
- Compare IaaS and PaaS in terms of deployment, resources, management, and accessibility.


# 3. Part A — Cloud Architecture

## 3.1 System Architecture

The university website follows a three-layer web application architecture:

**Presentation Layer:** This layer provides the user interface using HTML, CSS, and JavaScript. It allows visitors to navigate the website and view university announcements.

**Application Layer:** This layer is implemented using Python Flask. It processes user requests, manages application logic, and communicates with the database.

**Data Layer:** PostgreSQL is used to store and manage announcements and other application data.

These layers work together to provide a dynamic and organized university website.

## 3.2 Selected Technologies

The following technologies were selected for the implementation:

| Technology | Role |
|---|---|
| Python | Programming language |
| Flask | Backend web framework |
| HTML | Web page structure |
| CSS | Interface styling |
| JavaScript | Frontend interactions |
| PostgreSQL | Relational database |
| Docker | Application containerization |
| Docker Compose | Container orchestration |
| Ubuntu | Operating system |
| VirtualBox | Virtualization platform |
| Render | Cloud deployment platform |
| GitHub | Source code hosting |

## 3.3 Deployment Approaches

The project uses two deployment environments.

The first environment is an Ubuntu virtual machine running locally through VirtualBox. Docker is used to run the Flask application and PostgreSQL database in separate containers.

The second environment uses Render as a cloud hosting platform. The application source code is connected to GitHub, and Render builds and deploys the web service.

Using these two environments makes it possible to compare local infrastructure management with cloud platform deployment.


# 4. Part B — Ubuntu Virtual Machine

## 4.1 Virtual Machine Creation

Oracle VirtualBox was used to create an Ubuntu virtual machine. This virtual machine provides an isolated environment for configuring and managing the project's server infrastructure.

Ubuntu was installed as the guest operating system, allowing the use of Linux commands and server administration tools.

## 4.2 Virtual Machine Resources

The virtual machine was configured with the following resources:

| Resource | Configuration |
|---|---|
| Operating System | Ubuntu 26.04.1 LTS |
| CPU | 2 vCPUs |
| RAM | Approximately 2.6 GiB |
| Disk Space | 25 GB |
| Hypervisor | Oracle VirtualBox |

These resources were sufficient to install the required software and run the web application and database containers.

## 4.3 Resource Monitoring

Several Linux commands were used to monitor the virtual machine's resources:

- `lscpu`: displays processor information and CPU configuration.
- `free -h`: displays memory and swap usage.
- `df -h`: displays disk space usage.
- `uptime`: displays system uptime and load averages.

These commands helped verify the virtual machine configuration and observe its resource consumption.

## 4.4 CPU Configuration Experiment

A CPU configuration experiment was performed by temporarily reducing the number of virtual CPUs from two to one.

The change was verified using the `lscpu` command inside Ubuntu.

After observing the modified configuration, the virtual machine was restored to its original configuration of two virtual CPUs.

This experiment demonstrated how computing resources can be adjusted according to system requirements.

# 5. Part C — Virtual Network Configuration

## 5.1 Network Adapter Configuration

The Ubuntu virtual machine was configured with two network adapters using VirtualBox.

The first adapter was configured in NAT mode to provide internet connectivity to the virtual machine.

The second adapter was configured in Host-only mode to allow direct communication between the Windows host machine and the Ubuntu virtual machine.

This configuration provides both internet access and a private communication network.

## 5.2 IP Address Configuration

The network interfaces were inspected using Linux networking commands.

The following IP addresses were obtained:

| Device | Network Mode | IP Address |
|---|---|---|
| Ubuntu VM | NAT | 10.0.2.15 |
| Ubuntu VM | Host-only | 192.168.56.101 |
| Windows Host | Host-only | 192.168.56.1 |

The NAT interface provides external network access, while the Host-only interface creates a private network between the host and guest systems.

## 5.3 Connectivity Tests

Several connectivity tests were performed to verify network communication.

The Ubuntu virtual machine successfully accessed the internet and resolved domain names.

A ping test from Windows to Ubuntu was successful, confirming communication through the Host-only network.

However, a ping test from Ubuntu to Windows was unsuccessful. This was likely related to Windows firewall settings blocking incoming ICMP requests.

## 5.4 Network Configuration Results

The experiment demonstrated the difference between NAT and Host-only networking.

NAT provides internet connectivity without exposing the virtual machine directly to the host's external network.

Host-only networking provides a private communication channel between the host and virtual machine.

Both adapters were useful for completing the project requirements.


# 6. Part D — Docker Deployment

## 6.1 Docker Environment Setup

Docker was installed and configured inside the Ubuntu virtual machine.

Docker Compose was used to define and manage the different services required by the university website.

The application was organized into two independent containers:

- Web container: runs the Flask application.
- Database container: runs the PostgreSQL database.

This separation makes the application easier to manage and maintain.

## 6.2 Docker Container Architecture

The project uses the following Docker components:

| Component | Description |
|---|---|
| Web Container | Runs the Flask application |
| Database Container | Runs PostgreSQL |
| Docker Bridge Network | Enables communication between containers |
| Named Volume | Stores database data persistently |
| Docker Compose | Manages the services |

The web container communicates with PostgreSQL through the internal Docker network using the database service name.

## 6.3 Flask Application Deployment

The Flask application was configured to run inside the web container.

Gunicorn was used as the production WSGI server to serve the Flask application.

The application was made accessible through port 5000 on the local machine.

The website was tested using the browser at:

http://127.0.0.1:5000

Both the homepage and the announcements page were accessible.

## 6.4 PostgreSQL Database Configuration

PostgreSQL was deployed in a separate container.

A dedicated database and database user were configured for the application.

The Flask application connects to PostgreSQL using environment variables. This keeps database configuration separate from the application source code.

## 6.5 CRUD Functionality Testing

The administration interface was tested using the four main database operations:

| Operation | Description | Result |
|---|---|---|
| Create | Add a new announcement | Successful |
| Read | Display announcements | Successful |
| Update | Modify an announcement | Successful |
| Delete | Remove an announcement | Successful |

These tests confirmed that the application could manage announcement records correctly.

## 6.6 Database Persistence Test

A database persistence test was performed to verify that stored data would not disappear when containers were restarted.

The containers were stopped and removed using:

`docker compose down`

They were then started again using:

`docker compose up -d`

The named Docker volume was preserved because the `-v` option was not used.

After restarting the containers, the previously stored announcements were still available.

This confirmed that database persistence was working correctly.


# 7. Part E — Cloud Deployment Using Render

## 7.1 Render Platform

Render was selected as the Platform as a Service (PaaS) provider for deploying the university website.

The project source code was stored in a GitHub repository and connected to Render.

Render used the project's Dockerfile to build and deploy the Flask web application.

The deployed application is publicly accessible through the following URL:

https://umbb-university-website.onrender.com

## 7.2 Web Service Configuration

A new Web Service was created on Render with the following configuration:

| Setting | Configuration |
|---|---|
| Service Name | umbb-university-website |
| Source Repository | GitHub |
| Branch | main |
| Region | Frankfurt |
| Runtime | Docker |
| Plan | Free |

The application configuration was provided through environment variables.

These variables include database connection settings and administrator configuration.

Sensitive values were kept outside the GitHub repository.

## 7.3 PostgreSQL Cloud Database

A separate PostgreSQL database was created using Render's managed database service.

The web service was configured to connect to the database using its internal hostname and database credentials.

This allowed the Flask application and PostgreSQL database to communicate within the Render environment.

## 7.4 Database Migration

The announcements table was created in the cloud PostgreSQL database.

Five announcements from the local database were transferred to the Render database.

The migration was verified by querying the database and checking the stored records.

All five announcements were successfully migrated.

## 7.5 Public Deployment Testing

After deployment, the public website was opened using its Render URL.

The following functionalities were tested:

- Accessing the homepage.
- Displaying university announcements.
- Administrator login.
- Creating a new announcement.
- Updating an existing announcement.
- Deleting an announcement.

All tested operations worked successfully.

The deployment demonstrated that the same Flask application could operate in a public cloud environment using a managed PostgreSQL database.

# 8. Part F — Comparison Between IaaS and PaaS

## 8.1 Infrastructure Comparison

The project used two different deployment approaches: an Ubuntu virtual machine representing IaaS and Render representing PaaS.

In the IaaS environment, the virtual machine was configured with two virtual CPUs, approximately 2.6 GiB of RAM, and a 25 GB virtual disk.

In the PaaS environment, Render provided a web service with 0.1 CPU and 512 MB RAM, together with a managed PostgreSQL database.

## 8.2 Deployment and Management

In the IaaS environment, the system administrator is responsible for configuring Ubuntu, installing Docker, managing containers, and configuring the network.

In the PaaS environment, Render simplifies deployment by connecting to GitHub and automatically building the application.

Therefore, PaaS requires less infrastructure administration than IaaS.

## 8.3 Database Management

In the virtual machine, PostgreSQL runs inside a Docker container and uses a named volume for persistent storage.

On Render, PostgreSQL is provided as a managed cloud database.

Both environments successfully stored and retrieved university announcements.

## 8.4 Advantages and Limitations

| Criteria | IaaS (VirtualBox VM) | PaaS (Render) |
|---|---|---|
| Configuration | Manual | Simplified |
| Infrastructure Control | High | Limited |
| Deployment | Docker Compose | GitHub and Dockerfile |
| Database Management | Self-managed | Managed service |
| Accessibility | Local environment | Public URL |
| Maintenance | More responsibility | Less responsibility |

IaaS provides greater control over the operating system and infrastructure, making it useful for learning system administration and virtualization.

PaaS simplifies deployment and makes applications publicly accessible, but the user has less control over the underlying infrastructure and may face free-tier limitations.

## 8.5 Overall Comparison

Both approaches successfully hosted the university website.

The virtual machine was useful for understanding virtualization, networking, Docker, and server administration.

Render provided a simpler deployment process and allowed users to access the website through a public URL.

# 9. Conclusion

This project provided practical experience in developing and deploying a dynamic university website using cloud computing technologies.

The application was developed using Python Flask and PostgreSQL. Docker was used to separate the web application and database into independent containers.

The Ubuntu virtual machine demonstrated the concepts of virtualization, resource monitoring, and network configuration.

The Docker deployment demonstrated container management, communication between services, CRUD operations, and persistent database storage.

The Render deployment demonstrated how a web application can be published online using a cloud platform and a managed database.

Finally, the comparison between IaaS and PaaS showed that IaaS provides greater infrastructure control, while PaaS simplifies deployment and maintenance.

Overall, the project achieved its main objectives and provided valuable practical knowledge of web development, virtualization, networking, containerization, database management, and cloud deployment.
