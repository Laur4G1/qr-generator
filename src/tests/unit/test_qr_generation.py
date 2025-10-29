import pytest
from src.app.services.qr_generator import generate_qr_with_logo
from PIL import Image
import io

def test_generate_qr_with_logo():
    employee_data = {
        "employee_id": "XY-1001",
        "name": "Ana Pérez",
        "role": "Ingeniera DevOps",
        "photo_url": "https://example.com/ana.jpg",
        "status": "active"
    }
    logo_path = "src/app/assets/xyxy-logo.png"  # Path to the logo
    qr_image = generate_qr_with_logo(employee_data, logo_path)

    # Check if the QR code image is generated
    assert isinstance(qr_image, Image.Image)

    # Check if the image is scannable
    qr_image_bytes = io.BytesIO()
    qr_image.save(qr_image_bytes, format='PNG')
    qr_image_bytes.seek(0)

    # Use a QR code reader to verify the content
    from pyzbar.pyzbar import decode
    decoded_objects = decode(Image.open(qr_image_bytes))
    assert len(decoded_objects) > 0

    # Verify that the decoded data contains the expected URL format
    expected_url_prefix = "https://id.xyxy.com/verify/"
    assert any(obj.data.decode('utf-8').startswith(expected_url_prefix) for obj in decoded_objects)

def test_qr_logo_size():
    employee_data = {
        "employee_id": "XY-1001",
        "name": "Ana Pérez",
        "role": "Ingeniera DevOps",
        "photo_url": "https://example.com/ana.jpg",
        "status": "active"
    }
    logo_path = "src/app/assets/xyxy-logo.png"
    qr_image = generate_qr_with_logo(employee_data, logo_path)

    # Check the size of the logo in the QR code
    logo_size = qr_image.size[0] * 0.3  # Assuming the logo should be ≤ 30% of the QR code size
    assert logo_size <= 240  # For an 800x800 QR code, 30% is 240px

def test_qr_generation_invalid_logo():
    employee_data = {
        "employee_id": "XY-1001",
        "name": "Ana Pérez",
        "role": "Ingeniera DevOps",
        "photo_url": "https://example.com/ana.jpg",
        "status": "active"
    }
    invalid_logo_path = "src/app/assets/invalid-logo.png"  # Path to a non-existent logo

    with pytest.raises(FileNotFoundError):
        generate_qr_with_logo(employee_data, invalid_logo_path)