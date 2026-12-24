from fastapi import FastAPI
from fastapi.responses import JSONResponse
#from tensorflow.keras.preprocessing.image import img_to_array
from keras.src.utils.image_utils import img_to_array
#from tensorflow.keras.models import load_model
from keras.src.saving.saving_api import load_model
import cv2
import numpy as np
import base64

from pydantic import BaseModel

class BaseImage(BaseModel):
    base1: str

app = FastAPI()
imgNet = load_model("Img_MobileNet.model")
all_class = ["Shop", "Not Shop"]

def decode_base64_to_image(base64_string):
    image_data = base64.b64decode(base64_string)
    image = cv2.imdecode(np.frombuffer(image_data, np.uint8), -1)
    return image

@app.post("/process_image/")
async def process_image(data: BaseImage):
    try:
        base_image = data.base1
        #print(base_image)

        # Decode base64 image
        image = decode_base64_to_image(base_image)

        orig = image.copy()

        # Convert the image to RGB (3 channels) if it has 4 channels
        if image.shape[-1] == 4:
            image = image[..., :3]

        image = cv2.resize(image, (224, 224))
        image = image.astype("float") / 255.0
        image = img_to_array(image)
        image = np.expand_dims(image, axis=0)

        # Pass the image through the pre-trained model
        prd_conf = imgNet.predict(image)[0]
        label = all_class[np.argmax(prd_conf)]

        # Format the model output as a dictionary
        output_data = {"result": label}

        return JSONResponse(content=output_data,status_code=200)
    except Exception as e:
        return JSONResponse(content={"error": str(e)})

'''if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)'''
