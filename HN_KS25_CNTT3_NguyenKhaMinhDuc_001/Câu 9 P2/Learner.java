// Learner class definition
public class Learner {
    private String learnerName;
    private int learnerId;
    private String learnerEmail;
    
    // Constructor with learner parameter
    public Learner(String learnerName, int learnerId) {
        this.learnerName = learnerName;
        this.learnerId = learnerId;
    }
    
    // Method to get learner information
    public String getLearnerInfo() {
        return "Learner: " + learnerName + " (ID: " + learnerId + ")";
    }
    
    // Getter for learner ID
    public int getLearnerId() {
        return learnerId;
    }
    
    // Method to update learner email
    public void setLearnerEmail(String learnerEmail) {
        this.learnerEmail = learnerEmail;
    }
    
    // Static method to create learner
    public static Learner createLearner(String name, int id) {
        Learner newLearner = new Learner(name, id);
        return newLearner;
    }
}

