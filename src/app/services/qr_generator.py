from PIL import Image
import qrcode
import io

def generate_qr_with_logo(data: str, logo_path: str, qr_size: int = 800, logo_size_ratio: float = 0.3) -> bytes:
    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    # Create an image from the QR Code instance
    qr_image = qr.make_image(fill_color="black", back_color="white").convert('RGB')

    # Load the logo
    logo = Image.open(logo_path)
    logo_size = int(qr_size * logo_size_ratio)
    logo = logo.resize((logo_size, logo_size), Image.ANTIALIAS)

    # Calculate logo position
    qr_width, qr_height = qr_image.size
    logo_position = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)

    # Overlay the logo on the QR code
    qr_image.paste(logo, logo_position, logo)

    # Save to a bytes buffer
    img_byte_arr = io.BytesIO()
    qr_image.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)

    return img_byte_arr.getvalue()