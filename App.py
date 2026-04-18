import streamlit as st
 
from api_calling import note_genarator,audio_generator,quiz_generator
from PIL import Image

st.title("Notes Summary and Quiz Genaration Software")
st.markdown("Upload 3 images for genarating summary")

st.divider()




with st.sidebar:
    st.header("Controls")
    
    images=st.file_uploader("Upload images of Your Notes",type=['jpg','png','jpeg'],
                            accept_multiple_files=True)
    if images:
        if len(images)>3:
            st.error("You can not Upload more then 3 images")
        else:
            col=st.columns(len(images))

            st.subheader("Uploaded images")

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    Sellected_option=st.selectbox(
        "Enter the difficulty of your quiz",
        ("Easy","Medium","Hard"),
        index=None
    )
    
    
    button=st.button("Sellect an option",type="primary")
    pil_images=[]
    if images:

        for img in images:
            pil_img=Image.open(img)
            pil_images.append(pil_img)

    if button:
        if not images:
            st.error("You have to upload a picture")
        if not Sellected_option:
            st.error("You have to sellect an option")


# a container for notes
if button and images:
    with st.container(border=True):
        
        
            st.subheader("summary of Your notes")
            
            with st.spinner("AI is working....."):
                
                genarated_note=note_genarator(pil_images)
                
                st.markdown(genarated_note)




# a container for audio
if button and images:
    with st.container(border=True):
        
    
            st.subheader("summary audio transmission")
            with st.spinner("AI is working....."):
                    genarated_note=genarated_note.replace("#","")
                    genarated_note=genarated_note.replace("@","")
                    genarated_note=genarated_note.replace("-","")
                    genarated_note=genarated_note.replace("*","")
                    genarted_audio=audio_generator(genarated_note)

                    
                    st.audio(genarted_audio)
        


# a container for quiz
if images and button:
    with st.container(border=True):
        

            st.subheader(f"Quiz difficulty level {Sellected_option}")
            with st.spinner():

                
                quizes=quiz_generator(pil_images,Sellected_option)
                st.markdown(quizes)