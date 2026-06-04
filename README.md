# 🦴 Bone Fracture Detection System

AI-assisted radiographic evaluation framework for bone fracture detection using deep learning (ResNet50).

---

## 🚀 Features
* **Anatomical Target Classification:** Automatically identifies if the uploaded X-ray is an Elbow, Hand, or Shoulder.
* **Fracture Detection:** Evaluates the identified bone structure to assess if it is fractured or normal.
* **Modern Web Interface:** Built with a polished, highly responsive medical-dashboard aesthetic using Streamlit.
* **Memory-Optimized Pipeline:** Dynamically manages heavy model constraints to ensure stable cloud execution.

---

## 🛠️ Project Structure
```text
📦 BONEPROJECT
 ├── 📁 images
 │    └── 📷 rules.jpeg            # System processing reference image
 ├── 📁 test                      # Small sample directory for immediate testing
 │    └── 📁 Elbow / Hand / Shoulder
 ├── 📁 weights                   # Core deep learning weights (.h5 models)
 │    ├── ResNet50_BodyParts.h5
 │    ├── ResNet50_Elbow_frac.h5
 │    ├── ResNet50_Hand_frac.h5
 │    └── ResNet50_Shoulder_frac.h5
 ├── 🐍 app.py                    # Streamlit web interface and layout
 ├── 🐍 predictions.py            # Neural network execution layer
 └── 📄 requirements.txt          # Python library checklist
