# Data Redundancy Removal System

Cloud-based system that detects and blocks duplicate and invalid data before it reaches the database.

## Features
- Normalizes input (case and extra spaces ignored)
- SHA-256 hash check to detect duplicates
- Rejects junk input as false positive
- Unique index in MongoDB Atlas as a second layer

## Tech Stack
Python, Flask, MongoDB Atlas, Render

## Live Demo
https://codealpha-data-redundancy-f990.onrender.com

## API
- POST /add with JSON {"data": "your text"}
- GET /records