import streamlit as st
import torch
from diffusers import StableDiffusionPipeline
from PIL import Image, ImageEnhance
import random
import io

# =========================
# Image Generator Class
# =========================
class ImageGenerator:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        if self.device == "cuda":
            self.sd_model = StableDiffusionPipeline.from_pretrained(
                "runwayml/stable-diffusion-v1-5", torch_dtype=torch.float16
            ).to(self.device)
        else:
            self.sd_model = StableDiffusionPipeline.from_pretrained(
                "runwayml/stable-diffusion-v1-5", torch_dtype=torch.float32
            ).to(self.device)

    def _truncate_prompt(self, prompt, max_tokens=77):
        words = prompt.split()
        if len(words) > max_tokens:
            st.warning(f"⚠️ Prompt too long! Using only the first {max_tokens} words.")
            words = words[:max_tokens]
        return " ".join(words)

    def _augment_prompt(self, prompt):
        extras = ["high quality", "4k", "ultra-detailed", "cinematic lighting"]
        return f"{prompt}, {random.choice(extras)}"

    def generate(self, prompt, guidance=7.5, steps=50):
        prompt = self._truncate_prompt(prompt)
        prompt = self._augment_prompt(prompt)
        image = self.sd_model(prompt, guidance_scale=guidance, num_inference_steps=steps).images[0]
        return self._enhance(image)

    def _enhance(self, image: Image.Image):
        image = ImageEnhance.Contrast(image).enhance(1.3)
        image = ImageEnhance.Sharpness(image).enhance(1.3)
        return image


# =========================
# Streamlit App
# =========================
def main():
    st.title("🎨 AI Image Generator ")

    prompt = st.text_area("✍️ Enter your prompt:", height=150)

    if st.button("🚀 Generate Image"):
        if prompt.strip() == "":
            st.error("⚠️ Please enter a prompt first.")
        else:
            with st.spinner("⏳ Generating image..."):
                ig = ImageGenerator()
                image = ig.generate(prompt)

                st.image(image, caption="✅ Generated Image", use_container_width=True)

                # Download button
                buf = io.BytesIO()
                image.save(buf, format="PNG")
                byte_im = buf.getvalue()

                st.download_button(
                    label="💾 Download Image",
                    data=byte_im,
                    file_name="generated_image.png",
                    mime="image/png"
                )


if __name__ == "__main__":
    main()
