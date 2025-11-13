class TextEditor:
    def __init__(self):
        self.undo_stack = []  
        self.redo_stack = []  
        self.document = ""    

    def make_change(self, new_text):
        self.undo_stack.append(self.document)
        self.document = new_text
        self.redo_stack.clear()  
        print("Change made successfully.")

    def undo(self):
        if not self.undo_stack:
            print("Nothing to undo!")
            return
        self.redo_stack.append(self.document)
        self.document = self.undo_stack.pop()
        print("Undo successful.")

    def redo(self):
        if not self.redo_stack:
            print("Nothing to redo!")
            return
        self.undo_stack.append(self.document)
        self.document = self.redo_stack.pop()
        print("Redo successful.")

    def display(self):
        print(f"Current Document: '{self.document}'")

if __name__ == "__main__":
    editor = TextEditor()

    while True:
        print("\n--- Text Editor Menu ---")
        print("1. Make a Change")
        print("2. Undo Last Change")
        print("3. Redo Last Change")
        print("4. Display Document")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            new_text = input("Enter new document text: ")
            editor.make_change(new_text)
        elif choice == '2':
            editor.undo()
        elif choice == '3':
            editor.redo()
        elif choice == '4':
            editor.display()
        elif choice == '5':
            print("Exiting Text Editor...")
            break
        else:
            print("Invalid choice! Please try again.")
