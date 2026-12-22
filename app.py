from flask import Flaskimport osapp = Flask(__name__)@app.route("/")def hello():    version = os.getenv("APP_VERSION", "v1.0")    return f"<h1>Hello Students! Running container build: {version}</h1>"if __name__ == "__main__":    app.run(host="0.0.0.0", port=5000)
File 2: Dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir flask
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
