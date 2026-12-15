# Restaurant Management System

A beginner-friendly Restaurant Management application built using Python and Flask. The application allows customers to browse the menu, register using their phone number, add food items to a cart, and complete an order.

## Application Preview

![Restaurant Management Application](screenshots/UI.png)

## Features

- Display available food items and their prices.
- Register new customers using their phone numbers.
- Identify existing customers using stored customer records.
- Add food items and quantities to a shopping cart.
- Calculate the total bill.
- Complete the checkout process.
- Store customer information in a CSV file.

## Technologies Used

- Python
- Flask
- HTML
- CSV
- Docker
- Gunicorn

## Project Structure

```text
restaurant_management/
├── app.py
├── main.py
├── menu.py
├── customers.py
├── requirements.txt
├── Dockerfile
├── templates/
├── data/
├── screenshots/
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/rainaa0277/Python_projects.git
cd restaurant_management
```

Create and activate a virtual environment:

```bash
python -m venv venv_foodapp
```

Windows:

```powershell
.\venv_foodapp\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python app.py
```

## Docker Hub Deployment

The application is containerized using Docker and the image is available on Docker Hub.

| Property | Value |
|---|---|
| Docker Hub Repository | `rishabraina2/restaurant-management` |
| Image Tag | `v2` |

### Pull the Docker Image

```bash
docker pull rishabraina2/restaurant-management:v2

### Run the Container

```bash
docker run -d -p 5000:5000 --name restaurant_mgmt_app rishabraina2/restaurant-management:v2
```

### Access the Application

Open the following URL in your browser:
```text
http://localhost:5000

For an EC2 deployment, access it using:
```text
http://YOUR_EC2_PUBLIC_IP:5000
```

## Future Improvements

- Integrate a database such as MySQL.
- Add order history.
- Implement payment integration.
- Add restaurant administrator functionality.
