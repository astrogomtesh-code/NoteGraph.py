# NoteGraph.py
a note app that keeps your notes which can be exremley useful
import json

notes = []
FILENAME = "notes.json"


def save_notes():
    with open(FILENAME, "w") as f:
        json.dump(notes, f, indent=4)


def load_notes():
    global notes
    try:
        with open(FILENAME, "r") as f:
            notes = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        notes = []


def add_note():
    id = input("Enter id: ")
    title = input("Enter title: ")
    content = input("Enter content: ")
    tags = input("Enter tags (comma separated): ").split(",")
    tags = [tag.strip() for tag in tags]
    notes.append({
        "id": id,
        "title": title,
        "content": content,
        "tags": tags,
        "links": []
    })

    save_notes()
    print("Note added")


def view_note():
    if not notes:
        print("No notes available")
        return

    for i, note in enumerate(notes, 1):
        print(f"{i}. {note['title']}")


def read_note():
    if not notes:
        print("No notes available")
        return

    view_note()

    while True:
        try:
            choice = int(input("Which note would you like to read: "))
            index = choice - 1

            if 0 <= index < len(notes):
                note = notes[index]
                print("\n--- Note ---")
                print("Title:", note["title"])
                print("Content:", note["content"])
                print("Tags:", note["tags"])
                print("Links:")
                for link_id in note.get("links" , []):
                    for n in notes:
                        if n["id"] == link_id:
                         print(" -", n["title"])
                break
            else:
                print("Invalid number. Try again.")

        except ValueError:
            print("Enter a valid number.")


def search_note():
    search = input("Search: ").lower()

    results = [c for c in notes if search in c["title"].lower()]

    if not results:
        print("No matches.")
        return

    for c in results:
        print("\n--- Match ---")
        print("Title:", c["title"])
        print("Content:", c["content"])
        print("Tags:", c["tags"])


def delete_note():
    if not notes:
        print("No notes available")
        return

    view_note()

    try:
        index = int(input("Select index: ")) - 1

        if 0 <= index < len(notes):
            notes.pop(index)
            save_notes()
            print("Deleted.")
        else:
            print("Invalid index.")

    except ValueError:
        print("Enter a valid number.")


def link_notes():
    if not notes:
        print("No notes available")
        return

    view_note()

    while True:
        try:
            index = int(input("Select note to link FROM: ")) - 1
            index2 = int(input("Select note to link TO: ")) - 1

            if 0 <= index < len(notes) and 0 <= index2 < len(notes):

                target_id = notes[index2]["id"]

                if target_id not in notes[index]["links"]:
                    notes[index]["links"].append(target_id)
                    save_notes()
                    print("Link added")
                    break
                else:
                    print("No duplicates allowed")

            else:
                print("Invalid selection. Try again.")

        except ValueError:
            print("Enter valid numbers.")

load_notes()


while True:
    print("\n1. Add note\n2. Read note\n3. Search\n4. Delete\n5. Link notes\n6. Quit")

    try:
        choice = int(input("Choose: "))
    except ValueError:
        print("Enter a number.")
        continue

    match choice:
        case 1: add_note()
        case 2: read_note()
        case 3: search_note()
        case 4: delete_note()
        case 5: link_notes()
        case 6: break
        case _: print("Invalid choice.")


input("Press Enter to exit...")
