import requests
from PyPDF2 import PdfReader

FAISS_SERVER = "http://127.0.0.1:8081"  # dirección de tu servidor FAISS

def cargar_pdf_en_faiss(pdf_path, chunk_size=400):
    # Leer PDF
    reader = PdfReader(pdf_path)
    texto_total = ""
    for page in reader.pages:
        texto_total += page.extract_text() + "\n"

    # Dividir en fragmentos
    palabras = texto_total.split()
    fragmentos = [
        " ".join(palabras[i:i+chunk_size])
        for i in range(0, len(palabras), chunk_size)
    ]

    # Guardar cada fragmento en FAISS
    for idx, frag in enumerate(fragmentos):
        payload = {"texto": frag, "respuesta": f"Fragmento {idx+1} del libro"}
        try:
            r = requests.post(f"{FAISS_SERVER}/guardar", json=payload)
            if r.status_code == 200:
                print(f"Fragmento {idx+1} guardado correctamente.")
            else:
                print(f"Error al guardar fragmento {idx+1}: {r.text}")
        except Exception as e:
            print(f"Error de conexión: {e}")

    print("Carga completa en FAISS.")

if __name__ == "__main__":
    # Cambiá el nombre del archivo PDF por el que quieras cargar
    cargar_pdf_en_faiss("libro_despido_laboral.pdf")