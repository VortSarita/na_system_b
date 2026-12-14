FROM python:3.11-slim

# Copy everything from the current folder into the /fastapi folder in the container
COPY . /fastapi/

# Set the working directory
WORKDIR /fastapi

# Install dependencies
RUN pip3 install fastapi[standard]

EXPOSE 8000

# Run the app
CMD ["fastapi", "run", "main.py"]