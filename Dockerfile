FROM pytorch/pytorch:2.0.0-cuda11.7-cudnn8-runtime

# Установка CUDA для GPU (если нужно)

WORKDIR /workspace
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY test.py download_model.py .
CMD ["python", "test.py"]

