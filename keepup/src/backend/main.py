from datetime import date

class Habit:
    def __init__(self, name, type, description):
        self.name = name
        self.created_at = date.today()
        self.type = type
        self.logs = []
        self.description = description
        self.streak = 0

    def check_in(self, journal):
      """If I click a button that I did the habit today, it should be saved."""
      log = {
        "date": date.today(),
        "journal": journal
    }
      self.logs.append(log)

    def get_created_at(self):
        return self.created_at

    def get_logs(self):
        return self.logs

    def get_type(self):
        return self.type

    def get_streak(self):
        return self.streak

    def modify_description(self, description):
        self.description = description
    def get_description(self):
        return self.description

      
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
      

    def addLog(self, name, journal):
        if name in self.habits:
            temp = self.habits[name]
            temp.check_in(journal)
        else:
            print("Habit is not present, add the habit first.")

    def getLog(self, name):
        print("Days you have continued your habit")
        if name in self.habits:
            temp = self.habits[name]
            return temp.get_logs()
    def modify_desc(self, name, description):
        if name in self.habits:
            temp = self.habits[name]
            temp.modify_description(description)
            print("Description modified successfully")
        else:
            print("Habit is not there, add the habit first")
    def get_desc(self, name):
        if name in self.habits:
            temp = self.habits[name]
            return temp.get_description()
        else:
            print("Habit is not added")
    

    

def main():
   h1 = HabitTracker()
   h1.addHabit("walking","health","I want to improve my health")
   h1.addHabit("Reading","Occasionally","I want to improve my cognitive skills")
   h1.addLog("walking","Didn't feel like walking, but went anyway")
   h1.addLog("Reading","Read this really good book, it got me hooked")
   print(h1.getLog("Reading"))
   print(h1.getLog("Swimming"))

if __name__ == "__main__":
    main()
    
