import os
import gradio as gr

# Set API key (recommended: move this to a .env file before pushing to GitHub)
os.environ["GOOGLE_API_KEY"] = "AQ.Ab8RN6J7j3BVnDJVIX96keS6PsL06xJedR9yE-dA1bRwTaUZ2A"

from src.crew import run_campus_ai


def chat_interface(query: str) -> str:
    # Input validation: stop immediately if input is empty
    if not query or not query.strip():
        return "⚠️ **Entry query is empty. Please provide a valid question.**"

    try:
        response = run_campus_ai(query.strip())
        return str(response)
    except Exception as e:
        return f"❌ **An error occurred:** {str(e)}"


with gr.Blocks(
    title="CampusAI Lite",
    theme=gr.themes.Soft(
        primary_hue="blue",
        secondary_hue="slate",
        neutral_hue="slate",
    ),
) as demo:
    gr.Markdown(
        """
        # 🎓 CampusAI Lite
        **Agentic University Information Assistant** — Ask anything about admissions, courses, exams, or campus facilities.
        """
    )

    with gr.Row():
        query_input = gr.Textbox(
            label="Your Question",
            placeholder="e.g., What are the exam dates or library timings?",
            lines=2,
            scale=4,
        )

    with gr.Row():
        submit_btn = gr.Button("Get Answer", variant="primary")
        clear_btn = gr.ClearButton(value="Clear")

    output_box = gr.Markdown(label="Agentic Response")

    # Wire up interactions (both button click and pressing Enter)
    submit_btn.click(fn=chat_interface, inputs=query_input, outputs=output_box)
    query_input.submit(fn=chat_interface, inputs=query_input, outputs=output_box)
    clear_btn.add([query_input, output_box])

if __name__ == "__main__":
    demo.launch(share=True)