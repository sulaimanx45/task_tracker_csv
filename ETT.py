import csv
class Tracker:
    ett = {}

    def add_employee(self,employee_name):
        self.ett[employee_name] = []
        return f'Employe added {employee_name}'

    def assign_task(self, employee_name, task_name, status='pending'):
        if employee_name in self.ett:
            task = {'task_name': task_name,'status': status}
            self.ett[employee_name].append(task)
            return 'Task added successfully'

    def complete_task(self, employee_name, task_name):
        if employee_name in self.ett:
            for task in self.ett[employee_name]:
                if task['task_name'] == task_name:
                    task['status'] = 'completed'
                    return 'Task completed'

    def get_employee_tasks(self, employee_name):
        if employee_name in self.ett:
            return print(employee_name, self.ett[employee_name])

    def get_pending_tasks(self):
        for employee, tasks in self.ett.items():
            for task in tasks:
                if task['status'] == 'pending':
                    print(f'{employee}:{task}')

    def get_employee_pending_tasks(self, employee_name):
        if employee_name in self.ett:
            pending = []
            for task in self.ett[employee_name]:
                if task['status'] == 'pending':
                    pending.append(task)
            return print({employee_name: pending})
        
    def save_csv(self, filename='ett.csv'):
        with open(filename, mode='w', newline='') as f:
            header = ['employee', 'task_name', 'status']
            writer = csv.DictWriter(f, fieldnames=header)
            writer.writeheader()
            for employee, tasks in self.ett.items():
                for task in tasks:
                    writer.writerow({'employee': employee, 'task_name': task['task_name'], 'status': task['status']})
        
    def load_csv(self, filename='ett.csv'):
            with open(filename, mode='r', newline='') as f:
                read = csv.DictReader(f)
                for row in read:
                    employee = row['employee']
                    task_name = row['task_name']
                    status = row['status']
                    print(employee, task_name, status)

tk= Tracker()
print(tk.add_employee('Sulaiman'))
print(tk.add_employee('Ah'))
print(tk.assign_task('Ah','Study'))
print(tk.assign_task('Sulaiman','make bed'))
print(tk.assign_task('Sulaiman','Go Gym'))
print(tk.complete_task('Sulaiman','Go Gym'))
# print(tk.ett)
# tk.save_csv('ets.csv')
# tk.load_csv('ets.csv')