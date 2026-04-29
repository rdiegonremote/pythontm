from fastapi import FastAPI # 1
app = FastAPI() # 2
@app.get("/saludo/{nombre}") # 3
def read_saludo(nombre: str): # 4
    return {"mensaje": f"Hola {nombre}, bienvenido a FastAPI!"} # 5
