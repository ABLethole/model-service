# Docker image name
IMAGE_NAME=model-service

# Build the Docker image
build-image:
	docker build -t $(IMAGE_NAME) .

# Run the container and expose it on port 8000
deploy-model:
	docker run -d -p 5000:5000 --name $(IMAGE_NAME)-container $(IMAGE_NAME)

# Optional: Stop and remove the container
stop-model:
	docker stop $(IMAGE_NAME)-container && docker rm $(IMAGE_NAME)-container

# Optional: Remove image
clean-image:
	docker rmi $(IMAGE_NAME)
