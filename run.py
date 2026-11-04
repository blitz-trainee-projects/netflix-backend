import uvicorn

# Start de API. Klik in PyCharm met rechts op dit bestand en kies Run of Debug.
if __name__ == "__main__":
    uvicorn.run("app.main:app", reload=True)
