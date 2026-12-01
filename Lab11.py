import os
import matplotlib.pyplot as plt

DATA_DIR = "data"
STUDENTS_FILE = os.path.join(DATA_DIR, "students.txt")
ASSIGNMENTS_FILE = os.path.join(DATA_DIR, "assignments.txt")
SUBMISSIONS_DIR = os.path.join(DATA_DIR, "submissions")


def load_students():
    students = {}
    with open(STUDENTS_FILE, "r") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            student_id = line[:3]
            name = line[3:].strip()
            students[name] = student_id
    return students


def load_assignments():
    with open(ASSIGNMENTS_FILE, "r") as file:
        lines = [line.strip() for line in file if line.strip() != ""]

    assignments = {}
    for i in range(0, len(lines), 3):
        name = lines[i]
        assignment_id = lines[i + 1]
        points = float(lines[i + 2])
        assignments[name] = (assignment_id, points)
    return assignments


def load_submissions():
    submissions = []
    for filename in os.listdir(SUBMISSIONS_DIR):
        path = os.path.join(SUBMISSIONS_DIR, filename)
        if not os.path.isfile(path):
            continue
        with open(path, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                student_id, assignment_id, percent = line.split("|")
                submissions.append((student_id.strip(), assignment_id.strip(), float(percent)))
    return submissions


def get_assignment_scores(assignment_id, submissions):
    scores = []
    for student_id, sub_assignment_id, percent in submissions:
        if sub_assignment_id == assignment_id:
            scores.append(percent)
    return scores


def student_grade(students, assignments, submissions):
    name = input("What is the student's name: ")
    if name not in students:
        print("Student not found")
        return

    student_id = students[name]

    points_by_id = {}
    for assignment_id, points in assignments.values():
        points_by_id[assignment_id] = points

    total_points = sum(points_by_id.values())
    earned = 0
    for sub_student_id, assignment_id, percent in submissions:
        if sub_student_id == student_id:
            earned += points_by_id[assignment_id] * percent / 100

    grade = earned / total_points * 100
    print(f"{round(grade)}%")


def assignment_statistics(assignments, submissions):
    name = input("What is the assignment name: ")
    if name not in assignments:
        print("Assignment not found")
        return

    assignment_id = assignments[name][0]
    scores = get_assignment_scores(assignment_id, submissions)

    print(f"Min: {int(min(scores))}%")
    print(f"Avg: {int(sum(scores) / len(scores))}%")
    print(f"Max: {int(max(scores))}%")


def assignment_graph(assignments, submissions):
    name = input("What is the assignment name: ")
    if name not in assignments:
        print("Assignment not found")
        return

    assignment_id = assignments[name][0]
    scores = get_assignment_scores(assignment_id, submissions)

    plt.hist(scores, bins=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
    plt.title(f"{name} Scores")
    plt.show()


def main():
    students = load_students()
    assignments = load_assignments()
    submissions = load_submissions()

    print("1. Student grade")
    print("2. Assignment statistics")
    print("3. Assignment graph")
    selection = input("Enter your selection: ")

    if selection == "1":
        student_grade(students, assignments, submissions)
    elif selection == "2":
        assignment_statistics(assignments, submissions)
    elif selection == "3":
        assignment_graph(assignments, submissions)


if __name__ == "__main__":
    main()
