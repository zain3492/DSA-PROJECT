# ============================================================
#  Data Structure Project
#  Topic    : Queue for Hospital Patient Management System
#  Student  : [Your Name]
#  Subject  : Data Structures
#  Date     : 24 June 2026
# ============================================================

# ---- Node Class (each patient is a node) -------------------

class Node:
    def __init__(self, patient_id, name, disease):
        self.patient_id = patient_id
        self.name       = name
        self.disease    = disease
        self.next       = None

# ---- Queue Implementation ----------------------------------

class Queue:
    def __init__(self):
        self.front = None
        self.rear  = None
        self.count = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, patient_id, name, disease):
        new_node = Node(patient_id, name, disease)
        if self.rear is None:
            self.front = new_node
            self.rear  = new_node
        else:
            self.rear.next = new_node
            self.rear      = new_node
        self.count += 1
        print(f"\n  Patient added  --> ID: {patient_id} | Name: {name} | Disease: {disease}")

    def dequeue(self):
        if self.is_empty():
            print("\n  No patients in queue.")
            return
        served = self.front
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.count -= 1
        print(f"\n  Patient served --> ID: {served.patient_id} | Name: {served.name} | Disease: {served.disease}")

    def peek(self):
        if self.is_empty():
            print("\n  Queue is empty. No patients waiting.")
            return
        p = self.front
        print(f"\n  Next patient   --> ID: {p.patient_id} | Name: {p.name} | Disease: {p.disease}")

    def show_all(self):
        if self.is_empty():
            print("\n  No patients in waiting queue.")
            return
        print(f"\n  Total patients waiting: {self.count}")
        print("  " + "-"*50)
        temp = self.front
        position = 1
        while temp is not None:
            print(f"  [{position}] ID: {temp.patient_id} | {temp.name} | {temp.disease}")
            temp = temp.next
            position += 1
        print("  " + "-"*50)

    def search(self, patient_id):
        temp = self.front
        pos  = 1
        while temp is not None:
            if temp.patient_id == patient_id:
                print(f"\n  Found at position {pos} --> {temp.name} | {temp.disease}")
                return
            temp = temp.next
            pos += 1
        print(f"\n  Patient ID {patient_id} not found in queue.")

# ---- Main Program / Live Demo -------------------------------

def menu():
    print("\n" + "="*48)
    print("   HOSPITAL PATIENT MANAGEMENT SYSTEM")
    print("   Data Structure: QUEUE (FIFO)")
    print("="*48)
    print("  1. Add New Patient")
    print("  2. Serve Next Patient (Doctor calls)")
    print("  3. Show Next Patient")
    print("  4. Show All Waiting Patients")
    print("  5. Search Patient by ID")
    print("  6. Exit")
    print("="*48)
    return input("  Choose option (1-6): ").strip()

def main():
    hospital = Queue()
    pid = 1001

    print("\n  Welcome to Hospital Patient Management System")
    print("  Powered by QUEUE Data Structure\n")

    while True:
        choice = menu()

        if choice == "1":
            name    = input("  Patient Name    : ").strip()
            disease = input("  Disease/Problem : ").strip()
            if name and disease:
                hospital.enqueue(pid, name, disease)
                pid += 1
            else:
                print("  Name and disease cannot be empty.")

        elif choice == "2":
            hospital.dequeue()

        elif choice == "3":
            hospital.peek()

        elif choice == "4":
            hospital.show_all()

        elif choice == "5":
            try:
                search_id = int(input("  Enter Patient ID: ").strip())
                hospital.search(search_id)
            except ValueError:
                print("  Please enter a valid numeric ID.")

        elif choice == "6":
            print("\n  System closed. Thank you!\n")
            break

        else:
            print("  Invalid option. Choose 1-6.")

if __name__ == "__main__":
    main()
