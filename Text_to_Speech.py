import pyttsx3
from docx import Document


def list_all_voices():
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    print("Available voices on this system:")
    for index, voice in enumerate(voices):
        print(f"{index}: {voice.name} - {voice.id}")


def docx_to_audio(doc_path, output_path):
    try:
        doc = Document(doc_path)
    except Exception as e:
        print(f"[Error] Could not load document: {e}")
        return

    full_text = [para.text for para in doc.paragraphs if para.text.strip()]
    text = '\n'.join(full_text)

    if not text:
        print("[Warning] Document is empty or has no readable text.")
        return

    engine = pyttsx3.init()
    voices = engine.getProperty('voices')

    # View available voices for debugging
    print("Available voices:")
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name} - {voice.id}")

    # Define preferred voice selection
    preferred_keywords = [ 'ravi']
    selected = False

    for voice in voices:
        if any(keyword in voice.name.lower() or keyword in voice.id.lower() for keyword in preferred_keywords):
            engine.setProperty('voice', voice.id)
            print(f"[Info] Using voice: {voice.name}")
            selected = True
            break

    if not selected:
        print("[Info] Preferred voice not found. Using default.")

    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)

    try:
        engine.save_to_file(text, output_path)
        engine.runAndWait()
        print(f"[Success] Audio saved to: {output_path}")
    except Exception as e:
        print(f"[Error] Failed to save audio: {e}")


if __name__ == "__main__":
    # TEMP: List all voices to verify what's available
    list_all_voices()

    # Once verified, use this
    # doc_path = r"path\to\your.docx"
    # output_path = r"path\to\output.wav"
    # docx_to_audio(doc_path, output_path)
