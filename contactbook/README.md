# Contact Book

A Python-based Contact Book application that allows users to manage, search, and organize their contacts in one place. Contact information is stored using CSV file storage.

## Application Preview

![Contact Book Application](screenshots/UI.png)

## Features

- **Add Contacts:** Save a contact's full name, phone number, email address, and city.
- **Search Contacts:** Find saved contacts by name or other available search criteria.
- **View Contacts:** Display all saved contacts in a structured table.
- **Delete Contacts:** Remove contacts that are no longer required.
- **Contact Count:** View the total number of saved contacts.
- **CSV Storage:** Store contact information locally using CSV files.

## Technologies Used

- Python
- Flask
- HTML
- CSV
- Docker
- Gunicorn

## Docker Hub Deployment

The application is containerized using Docker and the image is available on Docker Hub.

| Property | Value |
|---|---|
| Docker Hub Repository | `rishabraina2/contactbook` |
| Image Tag | `1.0` |

### Pull the Docker Image

```bash
docker pull rishabraina2/contactbook:1.0
```

### Run the Container

```bash
docker run -d -p 5000:5000 --name contactbook_app rishabraina2/contactbook:1.0
```

### Access the Application

Open the following URL in your browser:

```text
http://localhost:5000
```

For an EC2 deployment, access it using:

```text
http://YOUR_EC2_PUBLIC_IP:5000
```

## Future Improvements

- Add contact update functionality.
- Implement duplicate contact validation.
- Introduce database integration using MySQL.
- Add user authentication.
- Improve contact filtering and sorting.
