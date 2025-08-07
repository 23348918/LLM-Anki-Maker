import streamlit as st
import os
from pptx_extraction import extract_slide_data


st.title("📚 Slide-to-Flashcard Generator")

uploaded_file = st.file_uploader("Upload a PowerPoint (.pptx)", type="pptx")
if uploaded_file:
    slides = extract_slide_data(uploaded_file)
    # slides = []
    total_slides = len(slides)

    st.sidebar.header("Slide Selection")
    selected = st.sidebar.multiselect(
        "Select slides to generate flashcards for",
        options=range(1, total_slides+1),
        default=list(range(1, total_slides+1))
    )

    st.header("🔍 Slide Previews")
    for i in selected:
        slide = slides[i-1]
        st.subheader(f"Slide {i}")
        st.text(slide["text"] or "(No text found)")
        for img_path in slide["images"]:
            st.image(img_path, caption=os.path.basename(img_path), use_container_width=True)

    if st.button("⚡ Generate Flashcards"):
        full_input = ""
        for i in selected:
            slide = slides[i-1]
            text = slide["text"]
            image_refs = "\n".join([f"[Image: {os.path.basename(img)}]" for img in slide["images"]])
            full_input += f"Slide {i}:\n{text}\n{image_refs}\n\n"

        with st.spinner("Generating flashcards..."):
            # output = generate_flashcards(full_input)
            output = "Test flashcard output"
            st.success("Done!")
            st.markdown("### 🧠 Flashcards")
            st.code(output)