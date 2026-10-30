import java.time.*;
/*HabitLog class takes care of the log entries, and represents one particular completion of a habit (Habit class). 
So a Habit can have different HabitLog objects (more like one-to-many relationship) */
class HabitLog{
    private final String habitId;
    private final LocalDate completionDate;
    private String journalEntry;
    public HabitLog(String habitId, String journalEntry, LocalDate completionDate){
         this.habitId = habitId;
         this.journalEntry = journalEntry;
         this.completionDate = completionDate;   
    }
    public HabitLog(String habitId, String journalEntry){
        this(habitId, journalEntry, LocalDate.now());
    }
    public LocalDate getCompletionDate(){
          return this.completionDate;
    } //Each day we should create a new object, to add the log for that day and that particular habit. 
    //Getting journal entry 
    //Retrieving journal entry is a responsibility that should be taken care by the Habit class which oversees the overall operations of a habit.
    //If I need journal entry for a particular day say (Nov 28th), it searches through the records and give one.
    /*Duplication check is done by Habit class, because HabitLog constructor will not have access to the other log records.
     An oject should generally be responsible for its own state, and an object that is managing a collection should be
     responsible for the sate of the collection. 
     Having said that, it is the responsibiliy of the Habit class to look through its collections and find if duplicates exist or not (basically a check-in procedure)*/
     public String getJournal(){
        return this.journalEntry;
     }
     public void modifyJournalEntry(String modified){
        this.journalEntry = modified;
     }
     public String getId(){
        return this.habitId;
     }
}