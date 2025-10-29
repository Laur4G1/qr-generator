from fastapi import FastAPI
from pydantic import BaseModel
import qrcode
from PIL import Image
import uuid
import os

app = FastAPI()

class Employee(BaseModel):
    employee_id: str
    name: str
    role: str
    photo_url: str
    status: str

def generate_qr_code(employee: Employee, logo_path: str, output_path: str):
    qr_data = f"https://id.xyxy.com/verify/{uuid.uuid4()}"
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(qr_data)
    qr.make(fit=True)

    qr_image = qr.make_image(fill_color="black", back_color="white")
    
    if logo_path:
        logo = Image.open(logo_path)
        logo.thumbnail((qr_image.size[0] * 0.3, qr_image.size[1] * 0.3))
        logo_position = ((qr_image.size[0] - logo.size[0]) // 2, (qr_image.size[1] - logo.size[1]) // 2)
        qr_image.paste(logo, logo_position, logo)

    qr_image.save(output_path)

@app.command()
def main(employee_id: str, name: str, role: str, photo_url: str, status: str, logo_path: str, output_path: str):
    employee = Employee(employee_id=employee_id, name=name, role=role, photo_url=photo_url, status=status)
    generate_qr_code(employee, logo_path, output_path)
    print(f"QR code generated and saved to {output_path}")

if __name__ == "__main__":
    import sys
    main(*sys.argv[1:])