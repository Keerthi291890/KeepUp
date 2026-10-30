import java.util.*;
import java.time.*;
public class Habit {
    private final String habitId;
    private String name;
    private final LocalDate creationDate;
    private String type;
    private String description;
    private ArrayList<HabitLog> logs;
    Habit(String habitId, String name, String type, String description){
        this.habitId = habitId;
        this.name = name;
        this.creationDate = LocalDate.now();
        this.type = type;
        this.description = description;
        logs = new ArrayList<>();
    }
    boolean addLog(HabitLog log){
        if(!log.getId().equals(this.habitId)) return false;
        for(HabitLog temp:logs){
            if(temp.getCompletionDate().equals(log.getCompletionDate())){
                return false;
            }
        }
              logs.add(log);
        return true;
    }
    String getJournalEntry(LocalDate date){
       for(HabitLog temp:logs){
        if(date.equals(temp.getCompletionDate())){
            return temp.getJournal();
        }
       }
       return null;
    }
    String getDescription(){
        return this.description;
    }
    void modifyDescription(String newone){
      this.description = newone;
    }
    ArrayList<HabitLog> getLogs(){
        ArrayList<HabitLog> copy = new ArrayList<>(this.logs);
        return copy;
    }
    boolean modifyJournal(LocalDate date, String newone){
         for(HabitLog temp:logs){
        if(date.equals(temp.getCompletionDate())){
            temp.modifyJournalEntry(newone);
            return true;
        }
       }
       return false;
    }
}
