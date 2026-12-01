import os

import gradio as gr
from groq import Groq


SYSTEM_PROMPT = (
    "You are a concise voice assistant. Answer in plain text that is easy to "
    "read aloud. Keep the answer short unless the user asks for detail."
)


def ask_groq(question: str) -> str:
    """Send recognized or typed text to Groq and return a spoken-style answer."""
    question = (question or "").strip()

    if not question:
        return "No question was received. Please speak again or type a question."
    if question.lower().startswith("error:"):
        return (
            "Speech recognition failed. Allow microphone access, use Chrome or "
            "Edge, or type your question instead."
        )

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return (
            "GROQ_API_KEY is not configured on the server. Add it to the "
            "environment variables and redeploy the application."
        )

    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": question},
            ],
            max_completion_tokens=1024,
        )
        answer = response.choices[0].message.content
        return answer.strip() if answer else "Groq returned an empty response."
    except Exception as exc:
        # Log only the error class so credentials and user text are not exposed.
        print(f"Groq request failed: {type(exc).__name__}")
        return (
            "The AI service is temporarily unavailable. Check the API key, "
            "model name, quota, and server logs, then try again."
        )


LISTEN_JS = """
() => new Promise((resolve) => {
    const Recognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!Recognition) {
        resolve("Error: Browser speech recognition is not supported.");
        return;
    }

    if (window.speechSynthesis) {
        window.speechSynthesis.cancel();
    }

    const recognition = new Recognition();
    recognition.lang = "en-SG";
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onresult = (event) => {
        resolve(event.results[0][0].transcript);
    };
    recognition.onerror = (event) => {
        resolve("Error: " + event.error);
    };
    recognition.onend = () => resolve("");

    try {
        recognition.start();
    } catch (error) {
        resolve("Error: " + error.message);
    }
})
"""


SPEAK_JS = """
(text) => {
    if (!text || !window.speechSynthesis) {
        return [];
    }

    window.speechSynthesis.cancel();
    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-SG";
    speech.rate = 1.0;
    window.speechSynthesis.speak(speech);
    return [];
}
"""


STOP_SPEAKING_JS = """
() => {
    if (window.speechSynthesis) {
        window.speechSynthesis.cancel();
    }
    return [];
}
"""


with gr.Blocks(title="AI Voice Assistant with Groq") as demo:
    gr.Markdown(
        """
        # AI Voice Assistant with Groq

        Press **Start Speaking**, allow microphone access, and ask a short
        question. The recognized text is sent to Groq and the answer is read
        aloud by your browser. You can also type a question and press
        **Ask Groq** when the microphone is unavailable.
        """
    )

    question = gr.Textbox(
        label="Recognized Text (or type a question)",
        placeholder="Ask a question here...",
        lines=3,
    )
    answer = gr.Textbox(
        label="Groq AI Response",
        placeholder="The answer will appear here.",
        lines=6,
    )

    with gr.Row():
        start = gr.Button("🎤 Start Speaking", variant="primary")
        ask = gr.Button("Ask Groq")
        replay = gr.Button("🔊 Replay Answer")
        clear = gr.Button("Clear")

    start.click(fn=None, outputs=question, js=LISTEN_JS).then(
        ask_groq, inputs=question, outputs=answer
    ).then(fn=None, inputs=answer, outputs=[], js=SPEAK_JS)

    ask.click(ask_groq, inputs=question, outputs=answer).then(
        fn=None, inputs=answer, outputs=[], js=SPEAK_JS
    )

    replay.click(fn=None, inputs=answer, outputs=[], js=SPEAK_JS)

    clear.click(
        lambda: ("", ""),
        outputs=[question, answer],
        js=STOP_SPEAKING_JS,
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
    )
