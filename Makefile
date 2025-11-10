# TOR-TRACE Makefile
# BEGINNER NOTE: Use this file to run common commands
# Usage: make <command>

.PHONY: help install setup train start stop test clean

help:
	@echo "TOR-TRACE Makefile Commands:"
	@echo "  make install    - Install all dependencies"
	@echo "  make setup      - Setup project (create venv, install deps, fetch nodes, train model)"
	@echo "  make train      - Train ML model"
	@echo "  make start      - Start all services"
	@echo "  make stop       - Stop all services"
	@echo "  make test       - Run tests"
	@echo "  make clean      - Clean generated files"

install:
	@echo "Installing Python dependencies..."
	pip install -r backend/requirements.txt
	pip install -r honeypot/requirements.txt
	@echo "Installing Node dependencies..."
	cd frontend && npm install

setup:
	@echo "Setting up TOR-TRACE..."
	python -m venv venv
	@echo "Virtual environment created. Please activate it:"
	@echo "  Linux/macOS: source venv/bin/activate"
	@echo "  Windows: venv\\Scripts\\activate"
	@echo "Then run: make install"
	@echo "Then run: make train"

train:
	@echo "Training ML model..."
	python scripts/fetch_tor_nodes.py
	python scripts/train_isolation_forest.py

start:
	@echo "Starting all services..."
	@echo "Please use demo/run_all.sh (Linux/macOS) or demo/run_all.bat (Windows)"

stop:
	@echo "Stopping services..."
	@pkill -f "python.*main.py" || true
	@pkill -f "python.*app.py" || true
	@pkill -f "npm.*dev" || true

test:
	@echo "Running tests..."
	pytest backend/tests/

clean:
	@echo "Cleaning generated files..."
	rm -rf __pycache__/
	rm -rf backend/__pycache__/
	rm -rf scripts/__pycache__/
	rm -rf honeypot/__pycache__/
	rm -rf frontend/node_modules/
	rm -rf frontend/dist/
	rm -rf data/temp_*
	rm -rf data/reports/*.pdf
	rm -rf logs/*.log


