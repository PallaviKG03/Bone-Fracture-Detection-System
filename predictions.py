import numpy as np
import tensorflow as tf
from keras.preprocessing import image
import gc  # Garbage collector to free up memory

categories_parts = ["Elbow", "Hand", "Shoulder"]
categories_fracture = ['fractured', 'normal']

def predict(img, model="Parts"):
    size = 224
    
    # Load ONLY the specific model required for this execution layer
    if model == 'Parts':
        chosen_model = tf.keras.models.load_model("weights/ResNet50_BodyParts.h5")
    elif model == 'Elbow':
        chosen_model = tf.keras.models.load_model("weights/ResNet50_Elbow_frac.h5")
    elif model == 'Hand':
        chosen_model = tf.keras.models.load_model("weights/ResNet50_Hand_frac.h5")
    elif model == 'Shoulder':
        chosen_model = tf.keras.models.load_model("weights/ResNet50_Shoulder_frac.h5")
    else:
        raise ValueError(f"Unknown model layer requested: {model}")

    # Image preprocessing
    temp_img = image.load_img(img, target_size=(size, size))
    x = image.img_to_array(temp_img)
    x = np.expand_dims(x, axis=0)
    images = np.vstack([x])
    
    # Run Prediction evaluation
    prediction = np.argmax(chosen_model.predict(images), axis=1)

    # Process final prediction string
    if model == 'Parts':
        prediction_str = categories_parts[prediction.item()]
    else:
        prediction_str = categories_fracture[prediction.item()]

    # Clear model from RAM immediately after predicting to prevent crashes
    del chosen_model
    tf.keras.backend.clear_session()
    gc.collect()

    return prediction_str