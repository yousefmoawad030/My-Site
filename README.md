# MO-YO Error Detector

A lightweight Python syntax analysis tool with a simple web interface and HTTP API.

MO-YO is an open-source project designed to help developers identify Python syntax errors through a simple and accessible interface.

Features

- Detects Python syntax errors.
- Reports error type, line number, column, and details.
- Provides a web-based interface.
- Includes an HTTP API for integration with other projects.
- Lightweight — built using Python's standard library.
- No external Python dependencies required.

Project Structure

MO-YO/
├── analyzer.py
├── api.py
├── index.html
├── README.md
├── requirements.txt
└── .gitignore

Requirements

- Python 3.13 or later
- Git (optional)

Installation

Clone the repository:

git clone git@github.com:yousefmoawad030/My-Site.git
cd My-Site

Run Locally

Start the API server:

python api.py

Open the web interface:

http://127.0.0.1:8000

API Endpoints

Health Check

GET /health

Checks whether the MO-YO server is running.

Analyze Python Code

POST /analyze
Content-Type: application/json

Example request:

{
  "code": "print('Hello, World!')"
}

Current Capabilities

MO-YO currently focuses on Python syntax analysis using Python's AST parser.

Not yet supported:

- Runtime error detection.
- Logical error detection.
- Automatic code correction.
- AI-powered debugging.

These capabilities may be considered for future development.

Project Status

Version: 0.1.0

Status: Early Development

MO-YO is an actively developing project. Contributions, suggestions, and feedback are welcome.

License

License information will be added in a future release.