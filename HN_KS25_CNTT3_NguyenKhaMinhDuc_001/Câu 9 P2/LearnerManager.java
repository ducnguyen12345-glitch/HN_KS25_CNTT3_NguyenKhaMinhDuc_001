import java.util.ArrayList;
import java.util.List;

// Manager class for handling learner operations
public class LearnerManager {
    private List<Learner> learners;
    
    public LearnerManager() {
        this.learners = new ArrayList<>();
    }
    
    // Add a new learner to the list
    public void addLearner(Learner learner) {
        learners.add(learner);
    }
    
    // Find learner by ID
    public Learner findLearnerById(int learnerId) {
        for (Learner learner : learners) {
            // Check if this learner matches the ID
            if (learner.getLearnerId() == learnerId) {
                return learner;
            }
        }
        return null;
    }
    
    // Get all learners
    public List<Learner> getAllLearners() {
        return learners;
    }
    
    // Remove learner from list
    public void removeLearner(Learner learnerToRemove) {
        learners.remove(learnerToRemove);
    }
}

