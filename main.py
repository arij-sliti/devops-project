from fastapi import FastAPI, Body
import onnxruntime as rt
import numpy as np
import os

app = FastAPI()


model_path = "model.onnx"

if os.path.exists(model_path):
    sess = rt.InferenceSession(model_path)
    input_name = sess.get_inputs()[0].name
    print("✅ Modèle ONNX chargé avec succès !")
else:
    sess = None
    print("❌ ERREUR : model.onnx introuvable dans /app/")

@app.get("/")
def read_root():
    return {"status": "online", "model_loaded": sess is not None}

@app.post("/predict")
def predict(data: list = Body(...)): # Le Body(...) force FastAPI à attendre du JSON
    if sess is None:
        return {"error": "Modèle non chargé sur le serveur"}

    try:

        input_array = np.array(data, dtype=np.float32)


        if input_array.ndim == 1:
            input_array = np.expand_dims(input_array, axis=0)

        prediction = sess.run(None, {input_name: input_array})
        return {"prediction": prediction[0].tolist()}
    except Exception as e:
        return {"error": str(e)} 