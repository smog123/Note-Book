notes = []

def menu():
    print("====== NOTES MANAGER ======")
    print()
    print("1 View Notes")
    print("2 Add Note")
    print("3 Delete Note")
    print("4 Save Notes")
    print ("5 Exit")

def view_notes():
    if notes:
        for i , note in enumerate(notes):
            print(i+1,note)
    else:
        try:
            with open("Note.txt","r") as file:
                for i,note in enumerate(file):
                    notes.append(note.strip())
        except FileNotFoundError:
            pass

def add_note():
    new_note=input("Enter a new note: ")
    if new_note.lower() in [note.lower() for note in notes]:
        print("Note Already exist")
    else:
        notes.append(new_note)
        print("Note successfully Added")
def delete_note():
    view_notes()
    try:
        del_note=int(input("Enter note number:"))
        if del_note < 1 or del_note > len(notes):
            print("Invalid number")
        else:
            notes.pop(del_note-1)
            print("Item successfully deleted")
    except ValueError:
        print("Invalid number")
def save_note():
    with open("Note.txt","w") as file:
        for note in notes:
            file.write(note + "\n")
        print("Note saved successfully")

while True:
    menu()
    try:
        choose = int(input("Choose a number"))
        if choose==1:
            view_notes()
        elif choose==2:
            add_note()
        elif choose==3:
            delete_note()
        elif choose==4:
            save_note()
        elif choose==5:
            print("Goodbye")
            break
    except ValueError:
        print("Invalid number")
