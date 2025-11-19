import csv

class Node:
    def __init__(self,task_name,duration,priority):
        self.task_name = task_name
        self.duration = duration
        self.priority = priority
        self.next = None
class linked_list:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_task(self,task_name,duration,priority):
        newNode = Node(task_name,duration,priority)
        if self.tail is None:
            self.head=self.tail=newNode
        else:
            self.tail.next=newNode
            self.tail=self.tail.next
        self.size += 1

    def remove_task(self,task_name):
        current = self.head
        previous = None
        if self.head is None:
            return False
        if self.head.task_name == task_name:
            self.head=self.head.next
            return True
        while current is not None:
            if current.task_name == task_name:
                previous.next = current.next
                return True
            previous = current
            current = current.next
        return False

    def display_tasks(self):
        current = self.head
        while current is not None:
            print(current.task_name)
            current = current.next

    def find_task(self,task_name):
        current = self.head
        while current is not None:
            if current.task_name == task_name:
                return current
            current = current.next
        return False

    def calculate_total_duration(self):
        current = self.head
        duration = 0
        while current is not None:
            duration += current.duration
            current = current.next
        return duration

    def read_tasks_from_csv(self,file_path):
        with open(file_path,newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                task_name = row['task_name']
                duration = int(row['duration'])
                priority = int(row['priority'])
                self.add_task(task_name,duration,priority)

    def sorted_insert_by_priority(self,head,node):
        if head is None or node.duration < head.duration:
            node.next = head
            return node
        current = head
        while current.next is not None and current.next.duration <= node.duration:
            current = current.next
        node.next = current.next
        current.next = node
        return head

    def reorder_tasks_by_priority(self):
        new_head = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = None
            new_head = self.sorted_insert_by_priority(new_head, current)
            current = next_node
        self.head = new_head


    def sorted_insert_by_priority_duration(self, head, node):
        if (head is None or
                node.priority < head.priority or
                (node.priority == head.priority and node.duration < head.duration)):
            node.next = head
            return node
        current = head
        while (current.next is not None and
            (current.next.priority < node.priority or
                (current.next.priority == node.priority and
                current.next.duration <= node.duration))):
            current = current.next
        node.next = current.next
        current.next = node
        return head

    def reorder_tasks_by_priority_duration(self):
        new_head = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = None
            new_head = self.sorted_insert_by_priority_duration(new_head, current)
            current = next_node  # verdergaan in oude lijst
        self.head = new_head

