from pptx import Presentation
import os

def extract_slide_data(pptx_file, image_dir="slide_images"):
    prs = Presentation(pptx_file)
    os.makedirs(image_dir, exist_ok=True)

    slides_data = []
    for idx, slide in enumerate(prs.slides):
        slide_text = []
        image_paths = []
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                slide_text.append(shape.text)
            if shape.shape_type == 13:  # picture
                image = shape.image
                ext = image.ext
                filename = f"slide{idx+1}_img{len(image_paths)+1}.{ext}"
                filepath = os.path.join(image_dir, filename)
                with open(filepath, "wb") as f:
                    f.write(image.blob)
                image_paths.append(filepath)
        slides_data.append({
            "text": "\n".join(slide_text),
            "images": image_paths
        })
    return slides_data