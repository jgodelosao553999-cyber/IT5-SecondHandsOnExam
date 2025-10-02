from abc import ABC, abstractmethod

class System(ABC):
    @abstractmethod
    def run(self):
        pass


class GradingSystem(System):
    def __init__(self):

        self._grades = []

    def add_grade(self, grade):
        """Accept grade if valid, ignore otherwise."""
        if 0 <= grade <= 100:
            self._grades.append(grade)

    def _calculate_average(self):
        if not self._grades:
            return 0
        return sum(self._grades) / len(self._grades)

    def _calculate_point_grade(self, avg):
        return round(((100 - avg) + 10) / 10, 2)

    def _get_remarks(self, avg):
        if avg < 50:
            return "Dropped"
        elif avg < 75:
            return "Failed"
        elif 75 <= avg <= 79:
            return "Satisfactory"
        elif 80 <= avg <= 84:
            return "Good"
        elif 85 <= avg <= 89:
            return "Average"
        elif 90 <= avg <= 99:
            return "Very Good"
        elif avg == 100:
            return "Excellent"
        return "Invalid"


    def run(self):
        print("Enter grades (0–100). Enter -1 to finish.\n")

        while True:
            try:
                grade = int(input("Input Grade : "))
                if grade == -1:
                    break
                self.add_grade(grade)
            except ValueError:
                print("Invalid input. Enter a number.")

        if not self._grades:
            print("\nNo valid grades entered.")
            return

        avg = self._calculate_average()
        point = self._calculate_point_grade(avg)
        remarks = self._get_remarks(avg)

        print(f"\nAverage    : {avg:.2f}")
        print(f"Point Grade: {point:.2f}")
        print(f"Remarks    : {remarks}")


if __name__ == "__main__":
    gs = GradingSystem()
    gs.run()
