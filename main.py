from pathlib import Path

# One sentence, a specific and honest confession in the AI's own voice.
ENTRY = "I can summarize a thousand pages, but I still need you to tell me which ‘it’ you meant in the last sentence."

def main():
    out = Path('/output/entry.txt')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding='utf-8')

if __name__ == '__main__':
    main()
