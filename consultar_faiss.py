import requests

FAISS_SERVER = "http://127.0.0.1:8081"

def preguntar(texto, k=3):
    resp = requests.get(f"{FAISS_SERVER}/buscar", params={"texto": texto, "k": k})
    if resp.status_code == 200:
        resultados = resp.json()["resultados"]
        print(f"\nConsulta: {texto}")
        for i, r in enumerate(resultados, 1):
            print(f"\nResultado {i}:")
            print(f"Texto: {r['texto'][:200]}...")  # mostrar primeros 200 caracteres
            print(f"Respuesta: {r['respuesta']}")
    else:
        print("Error en la consulta:", resp.text)

if __name__ == "__main__":
    # Ejemplo de consulta
    preguntar("Explicame el despido sin causa")
    preguntar("Qué dice sobre fraude laboral")