\# Dockerized Student Management System



A simple Student Management System built using \*\*Python Flask and MySQL\*\*, containerized with \*\*Docker\*\* and \*\*Docker Compose\*\*.



This project demonstrates how to deploy a web application and database together using multiple Docker containers.



\## Features



\- Add new student records.

\- View the list of students.

\- Store student information in MySQL.

\- Automatically initialize the database and students table.

\- Connect Flask and MySQL using Docker Compose networking.

\- Persist database records using Docker volumes.

\- Configure database credentials through environment variables.

\- MySQL health checks and container startup dependency management.



\## Application Screenshot



!\[Student Management System](screenshots/student-management.webp)



The application allows users to add student records and view

the stored records retrieved from the MySQL database.





\## Tech Stack



| Technology | Purpose |

|---|---|

| Python | Backend programming |

| Flask | Web framework |

| MySQL 8.4 | Database |

| PyMySQL | MySQL connectivity |

| Docker | Application containerization |

| Docker Compose | Multi-container orchestration |

| Git \& GitHub | Version control |



\## Project Structure



```text

Dockerized-Student-Management-System/

│

├── app.py

├── Dockerfile

├── docker-compose.yml

├── requirements.txt

├── .env.example

├── .gitignore

└── README.md

```



\## Architecture



```text

&#x20;       User Browser

&#x20;            |

&#x20;            | localhost:5000

&#x20;            |

&#x20;      Flask Web App

&#x20;      (Docker Container)

&#x20;            |

&#x20;            | Docker Network

&#x20;            |

&#x20;       MySQL Database

&#x20;      (Docker Container)

&#x20;            |

&#x20;            |

&#x20;      Docker Volume

&#x20;     (Data Persistence)

```



\## Prerequisites



Install the following tools:



\- Docker Desktop

\- Git

\- Web browser



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/KadavalaManisha/Dockerized-Student-Management-System.git

```



\### 2. Navigate to the project directory



```bash

cd Dockerized-Student-Management-System

```



\### 3. Create the environment file



On Windows CMD:



```cmd

copy .env.example .env

```



Open `.env` and configure your local database credentials.



\### 4. Build and start containers



```bash

docker compose up --build -d

```



\### 5. Check container status



```bash

docker compose ps

```



\### 6. Access the application



Open your browser:



http://localhost:5000



You can now add students and view their records.



\## Useful Docker Commands



| Command | Description |

|---|---|

| `docker compose up --build -d` | Build and start containers |

| `docker compose ps` | Check container status |

| `docker compose logs -f` | View application logs |

| `docker compose logs web` | View Flask logs |

| `docker compose down` | Stop and remove containers |

| `docker compose down -v` | Remove containers and database volume |



\*\*Note:\*\* `docker compose down -v` deletes the database volume and its stored data. Use it carefully.



\## Database Persistence



The MySQL database uses a named Docker volume:



```yaml

volumes:

&#x20; - mysql\_data:/var/lib/mysql

```



This allows database records to persist when containers are stopped and recreated, provided the volume is retained.



\## Security



\- Database credentials are stored in a local `.env` file.

\- `.env` is excluded using `.gitignore`.

\- `.env.example` provides placeholder configuration for other developers.

\- Never commit real passwords or production credentials.



\## Future Improvements



\- Edit and delete student records.

\- Add student search functionality.

\- Create a React frontend.

\- Add user authentication.

\- Implement CI/CD using GitHub Actions.

\- Deploy the application to a cloud platform.



\## Author



\*\*Manisha Kadavala\*\*



MCA Graduate | Aspiring DevOps \& Cloud Engineer



GitHub: https://github.com/KadavalaManisha



\---



If you find this project useful, feel free to explore the repository and connect with me!



