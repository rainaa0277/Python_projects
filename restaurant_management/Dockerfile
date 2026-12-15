FROM python:3.11-slim

#In out local machine contactbook is localdir
#Therefore on docker inside container, it will be inside app dir
#So we are setting up a directory inside docker container 
WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# First . = entire current build context on your Windows computer.
# Second . = current working directory inside the container, which is /app.

COPY . .

# Directory to create inside the image
# -p means > create parent directories if necessary, don't fail if the directory already exists
# One important detail: 'COPY . .' may already have copied the data directory. 
# In that case, mkdir -p simply ensures it exists.
RUN mkdir -p /app/data

# Flask application runs on port 5000
EXPOSE 5000


# This is the instruction that tells Docker what command to execute when a container starts
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]