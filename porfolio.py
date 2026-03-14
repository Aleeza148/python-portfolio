import gradio as gr

# -------- Portfolio Information --------
name = "Aleeza Batool"
title = "Python Developer | AI Enthusiast"

about_text = """
Hello! I am a passionate Python developer who enjoys building AI tools,
automation scripts, and interactive web apps using Python.

I love exploring machine learning, web development, and creative coding.
"""

email = "aleeza@example.com"
github = "https://github.com/aleeza"
linkedin = "https://linkedin.com/in/aleeza"


# -------- Images --------
 
project1_img = "https://images.unsplash.com/photo-1677442136019-21780ecad995"
project2_img = "https://images.unsplash.com/photo-1555949963-aa79dcee981c"
project3_img = "https://images.unsplash.com/photo-1518779578993-ec3579fee39f"


# -------- Portfolio Layout --------
with gr.Blocks(theme=gr.themes.Soft()) as portfolio:

    gr.Markdown(f"# {name}")
    gr.Markdown(f"### {title}")

    with gr.Row():
         

        gr.Markdown(about_text)

    # -------- Skills --------
    with gr.Tab("Skills"):
        gr.Markdown("""
        ### My Skills
        
        - Python  
        - Machine Learning  
        - Web Development  
        - Data Analysis  
        - Automation  
        - Gradio Apps  
        """)

    # -------- Projects --------
    with gr.Tab("Projects"):

        with gr.Row():
            with gr.Column():
                gr.Image(project1_img)
                gr.Markdown("### AI Chatbot")
                gr.Markdown("A chatbot built with Python and NLP.")

            with gr.Column():
                gr.Image(project2_img)
                gr.Markdown("### Weather App")
                gr.Markdown("A weather app using API integration.")

            with gr.Column():
                gr.Image(project3_img)
                gr.Markdown("### Automation Tool")
                gr.Markdown("Python automation scripts for daily tasks.")

    # -------- Contact --------
    with gr.Tab("Contact"):

        gr.Markdown(f"""
        📧 Email: {email}  
        💻 GitHub: {github}  
        🔗 LinkedIn: {linkedin}
        """)

portfolio.launch()