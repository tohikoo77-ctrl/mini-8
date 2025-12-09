FROM python:3.13

# Workdir container ichida
WORKDIR /main

# requirements copy
COPY requirements.txt /main/

# Install all packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . /main/

# Open port
EXPOSE 8000

# Run Django when container starts
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
