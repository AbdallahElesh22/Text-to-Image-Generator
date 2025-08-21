# 📌 Text-to-Image Generator (Stable Diffusion + Hugging Face + Streamlit)

## 🚀 Project Overview

This project is a **Text-to-Image Generator** built with **Hugging Face Diffusers** and **Streamlit**.
It allows users to enter a text prompt and generate high-quality AI images using **Stable Diffusion**.

---

## 🛠️ Features

* Generate images from text prompts using **Stable Diffusion**
* User-friendly **Streamlit Web App**
* Adjustable parameters:

  * Prompt text
  * Number of inference steps
  * Image size
* Fast & optimized with **GPU acceleration** (if available)

---

## 📂 Project Structure

```
text-to-image-generator/
│── app.py              # Main Streamlit application
│── requirements.txt    # Python dependencies
│── README.md           # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/text-to-image-generator.git
cd text-to-image-generator
```

### 2️⃣ Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Add Hugging Face Token

* Create an account on [Hugging Face](https://huggingface.co)
* Get your **Access Token** from: [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
* Login from terminal:

```bash
huggingface-cli login
```

---

## ▶️ Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Then open your browser at:

```
http://localhost:8501
```

Enter your prompt, set parameters, and generate images instantly!

---

## 📦 Requirements

* Python 3.8+
* Streamlit
* Diffusers
* Transformers
* Torch (with CUDA if GPU available)

Install via:

```bash
pip install -r requirements.txt
```

---

## 🎯 Example

**Prompt:**

```
A futuristic city with flying cars at sunset, ultra realistic
```

**Output:**
An AI-generated image of a futuristic city with flying cars at sunset.

---

## 🤝 Contributing

Contributions are welcome! Feel free to **fork**, submit **issues**, or create **pull requests**.

---

## 📜 License

This project is licensed under the **MIT License**.
