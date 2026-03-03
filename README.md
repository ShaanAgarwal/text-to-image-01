docker build -t sd3-flask-api .
docker run --gpus all -p 5000:5000 -v ${pwd}/output:/output sd3-flask-api