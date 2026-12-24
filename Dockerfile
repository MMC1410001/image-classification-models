# Use the official Python image
FROM python
FROM tensorflow/tensorflow:latest

# Set the working directory
WORKDIR /app
COPY . /app
# Copy the application files to the container
#COPY app/ app/
COPY ./requirements.txt .
#COPY app /app
COPY . .
# Install dependencies
#RUN pip install tensorflow
#RUN python3 -m pip install --upgrade https://storage.googleapis.com/tensorflow/mac/cpu/tensorflow-0.12.0-py3-none-any.whl
#RUN pip install --no-cache-dir -r requirements.txt 
RUN pip install tensorflow tensorflow-io
RUN pip install  -r requirements.txt
RUN apt-get update && apt-get install ffmpeg libsm6 libxext6  -y
RUN pip install opencv-python
#COPY . .
# Expose the port the app runs on
EXPOSE 8000

# Command to run the application
#CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "app.main:app", "--bind", "0.0.0.0:8000", "--workers", "4"]
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]