# Makefile

.PHONY: install lint test build deploy clean

install:
	pip install -r requirements.txt

lint:
	flake8 src

test:
	pytest src/tests/unit

build:
	@echo "Building the application..."

deploy:
	./scripts/deploy.sh

clean:
	@echo "Cleaning up..."