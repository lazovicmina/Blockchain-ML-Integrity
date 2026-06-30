# Blockchain Dataset Integrity Verification

A web application for verifying the integrity of Machine Learning datasets using SHA-256 hashing and blockchain architecture.
The system allows users to register datasets, verify their integrity, and maintain a blockchain-based history of registered datasets before they are used in Machine Learning models.

## Features
- Register CSV datasets
- Generate SHA-256 hash for every uploaded dataset
- Store dataset information in a blockchain structure
- Save blockchain records in SQLite
- Verify dataset integrity
- Display blockchain history
- Simple and user-friendly web interface

## Technologies
- Python
- Flask
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- Bootstrap Icons

## Project Structure
Blockchain-ML-Integrity/
app.py
config.py
requirements.txt
database/
models/
routes/
services/
static/
templates/
uploads/
sample_data/
README.md

## Application Workflow
- Upload Dataset
- Generate SHA-256 Hash
- Create Blockchain Block
- Store Block in SQLite
- Verify Dataset Integrity
- Ready for Machine Learning

## Security Mechanisms
The application implements several security mechanisms:
- SHA-256 hashing for dataset fingerprinting
- Blockchain architecture for immutable record chaining
- Integrity verification through hash comparison
- SQLite persistence for blockchain records

## Author
Mina Lazović