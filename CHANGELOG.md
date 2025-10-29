# Changelog for xyxy-id-service

## [Unreleased]
### Added
- Initial project setup with FastAPI.
- API routes for generating and verifying QR codes.
- Admin routes for managing QR tokens.
- Employee model definition.
- QR code generation service with logo overlay.
- Token service for creating, expiring, and revoking tokens.
- DynamoDB integration for storing employee data and tokens.
- HTML template for displaying employee information.

### Changed
- Updated project structure to separate concerns (API, services, models).
- Enhanced security features for token generation and validation.

### Fixed
- Resolved issues with QR code readability when overlaying logos.

## [1.0.0] - YYYY-MM-DD
### Added
- Complete implementation of QR code generation and verification.
- Command-line interface for generating QR codes.
- Unit tests for QR generation, token service, and storage interactions.
- Integration tests for token resolution and revocation.
- End-to-end tests for the QR code generation and verification process.
- Infrastructure as Code (IaC) setup using Terraform and CloudFormation.
- CI/CD pipeline configuration with GitHub Actions.

### Changed
- Improved logging and error handling throughout the application.

### Fixed
- Minor bugs related to token expiration logic.

## [1.0.1] - YYYY-MM-DD
### Fixed
- Security enhancements for token generation to ensure unguessability.
- Updated dependencies in requirements.txt for security patches.

## [1.1.0] - YYYY-MM-DD
### Added
- Support for generating both PNG and SVG formats for QR codes.
- Documentation updates in README.md and CHANGELOG.md.

### Changed
- Refactored code for better maintainability and readability.

### Fixed
- Fixed issues with the display of employee information in the HTML template.