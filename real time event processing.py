from collections import deque
class EventProcessingSystem:
    def __init__(self):
        self.event_queue = deque()  

    def add_event(self, event):
        self.event_queue.append(event)
        print(f" Event '{event}' added to the queue.")

    def process_next_event(self):
        if not self.event_queue:
            print("No events to process!")
            return
        event = self.event_queue.popleft()
        print(f"Processing event: '{event}'")

    def display_pending_events(self):
        if not self.event_queue:
            print("No pending events.")
        else:
            print("Pending Events:")
            for i, event in enumerate(self.event_queue, start=1):
                print(f"{i}. {event}")

    def cancel_event(self, event):
        if event in self.event_queue:
            self.event_queue.remove(event)
            print(f"Event '{event}' canceled successfully.")
        else:
            print(f"Event '{event}' not found in the queue or already processed.")

if __name__ == "__main__":
    system = EventProcessingSystem()

    while True:
        print("\n--- Real-Time Event Processing System ---")
        print("1. Add Event")
        print("2. Process Next Event")
        print("3. Display Pending Events")
        print("4. Cancel an Event")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            event = input("Enter the event name: ")
            system.add_event(event)
        elif choice == '2':
            system.process_next_event()
        elif choice == '3':
            system.display_pending_events()
        elif choice == '4':
            event = input("Enter the event name to cancel: ")
            system.cancel_event(event)
        elif choice == '5':
            print("Exiting Event Processing System...")
            break
        else:
            print("Invalid choice! Please try again.")
