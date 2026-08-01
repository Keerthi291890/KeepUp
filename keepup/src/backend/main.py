from datetime import date

class Habit:
    def __init__(self, name, type, description):
        self.name = name
        self.created_at = date.today()
        self.type = type
        self.logs = []
        self.description = description
        self.streak = 0

    def check_in(self):
     """If I click a button that I did the habit today, it should be saved. What data structure should I use for saving the logs?"""
     self.logs.append(date.today())

    def get_created_at(self):
        return self.created_at

    def get_logs(self):
        return self.logs

    def get_type(self):
        return self.type

    def get_streak(self):
        return self.streak

      
class HabitTracker:
    def __init__(self):
        self.habits = {}
    def addHabit(self, name, type, description):
        habit = Habit(name, type, description)
        self.habits[name] = habit
        print("Habit created successfully!!!")

    def deleteHabit(self, name): 
      """How do I delete the habit??? The habit doesn't delete itself,  since we are keeping a 
         track of all the habit objects created, the tracker will delete it from its storage."""
      if name in self.habits:
          self.habits.pop(name)
      else:
          print("Habit is not present")
      

    def addLog(self, name):
        if name in self.habits:
            temp = self.habits[name]
            temp.check_in()
        else:
            print("Habit is not present, add the habit first.")

    def getLog(self, name):
        print("Days you have continued your habit")
        if name in self.habits:
            temp = self.habits[name]
            temp.get_logs()

    

    

def main():
   h1 = HabitTracker()
   h1.addHabit("walking")
   h1.addHabit("painting")
   h1.addHabit("cooking")
   h1.addLog("cooking")
   h1.getLog("cooking")

if __name__ == "__main__":
    main()
    
