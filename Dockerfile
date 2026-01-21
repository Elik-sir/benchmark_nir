# Use the official Python image as a base
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /usr/src/app

# (Optional) Copy requirements file and install dependencies
# If you don't have requirements, you can omit these two lines
RUN pip install hipporag

# Copy the Python script into the container's working directory
COPY . .

# Define the command to run the script when the container starts
CMD [ "python", "./hippo_rag2.py" ]
