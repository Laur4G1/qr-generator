# xyxy-id-service

## Overview
The `xyxy-id-service` project provides a secure and efficient way to generate QR codes for employee identification, replacing physical cards with digital solutions. Each QR code links to a unique URL that displays public employee information, ensuring easy verification while maintaining privacy.

## Features
- Generate QR codes with an overlay logo.
- Secure token generation and management.
- Publicly accessible employee information with controlled visibility.
- Integration with AWS services for scalability and reliability.
- Comprehensive testing suite including unit, integration, and end-to-end tests.

## Project Structure
```
xyxy-id-service
├── src
│   ├── app
│   ├── cli
│   └── tests
├── infra
├── scripts
├── .github
├── .env.template
├── requirements.txt
├── pyproject.toml
├── Makefile
├── README.md
├── DEPLOYMENT.md
├── CHANGELOG.md
├── LICENSE
└── .gitignore
```

## Getting Started

### Prerequisites
- Python 3.8 or higher
- AWS account for deploying the application
- Docker (optional, for local development)

### Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/xyxy-id-service.git
   cd xyxy-id-service
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Copy `.env.template` to `.env` and fill in the required values.

### Running the Application
To run the application locally, use the provided script:
```
./scripts/local_run.sh
```

### Generating QR Codes
To generate a QR code for an employee, use the CLI:
```
python src/cli/generate_qr.py --employee_id XY-1001 --name "Ana Pérez" --role "Ingeniera DevOps" --photo_url "https://example.com/ana.jpg" --status "active"
```

### Testing
Run the tests to ensure everything is functioning correctly:
```
make test
```

## Deployment
For deployment instructions, refer to `DEPLOYMENT.md`.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.