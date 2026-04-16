import streamlit as st
from api_calling import audio_transcription, note_generator, quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quizzes.")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader("Upload the images of your notes",
                                       accept_multiple_files=True,
                                      type=["jpg", "jpeg", "png"]
                                        )
    
    pil_images=[]
    for img in images:
        pil_image = Image.open(img)
        pil_images.append(pil_image)
          
    if images:
        if len(images) > 3:
            st.error("Please upload a maximum of 3 images.")
        else:
            st.subheader("Uploaded Images")
            col=st.columns(len(images))
            
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    selected_option = st.selectbox(
       "Enter the difficulty level of the quiz", 
        ["Easy", "Medium", "Hard"],
        index=None
    )
    if selected_option:
        st.markdown(f"You have selected **{selected_option}** difficulty level for the quiz.")  
    else:
        st.error("Please select a difficulty level for the quiz.")   


    pressed = st.button("Generate Summary and Quiz",type="primary") 

if pressed:
    if not images:
        st.error("Please upload at least one image to generate summary and quiz.")
    if not selected_option:
        st.error("Please select a difficulty level for the quiz.")

    if images and selected_option:

        # note  
        with st.container(border=True):
            st.subheader("Generated Note Summary") 
            with st.spinner("Generating note summary..."):
               generated_notes=note_generator(pil_images)
               st.markdown(generated_notes)

        # Audio
        with st.container(border=True):
            st.subheader("Audio Summary") 
            with st.spinner("Generating note summary..."):
               
               generated_notes=generated_notes.replace("\n", " ")  # Replace newlines with spaces
               generated_notes=generated_notes.replace("#", "")  # Remove markdown headers
               generated_notes=generated_notes.replace("*", "")  # Remove markdown bullet points
               generated_notes=generated_notes.replace("-", "")  # Remove markdown bullet points
               generated_notes=generated_notes.replace("**", "")  # Remove markdown bold formatting
               generated_notes=generated_notes.replace("_", "")  # Remove markdown italic formatting
               generated_notes=generated_notes.replace("`", "")  # Remove markdown code formatting
               generated_notes=generated_notes.replace("[", "")  # Remove markdown links
               generated_notes=generated_notes.replace("]", "")  # Remove markdown links    
               generated_notes=generated_notes.replace("(", "")  # Remove markdown links
               generated_notes=generated_notes.replace(")", "")  # Remove markdown links
               generated_notes=generated_notes.replace(">", "")  # Remove markdown blockquotes
               generated_notes=generated_notes.replace("<", "")  # Remove markdown blockquotes
               generated_notes=generated_notes.replace("|", "")  # Remove markdown tables
               generated_notes=generated_notes.replace("~", "")  # Remove markdown strikethrough
               
               
            

               audio_transcript=audio_transcription(generated_notes)
               st.audio(audio_transcript)

        # quiz
        with st.container(border=True):
            st.subheader(f"Quiz - {selected_option} Difficulty") 
            with st.spinner("Generating quiz..."):
               generated_quiz=quiz_generator(pil_images, selected_option)
               st.markdown(generated_quiz)
            


        
               