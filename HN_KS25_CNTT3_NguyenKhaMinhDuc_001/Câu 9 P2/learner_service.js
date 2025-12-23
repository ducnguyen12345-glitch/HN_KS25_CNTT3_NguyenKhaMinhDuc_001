// Learner service for JavaScript
class LearnerService {
    constructor() {
        this.learners = [];
    }
    
    // Add a new learner
    addLearner(learner) {
        this.learners.push(learner);
    }
    
    // Find learner by ID
    findLearnerById(learnerId) {
        return this.learners.find(learner => learner.id === learnerId);
    }
    
    // Get all learners
    getAllLearners() {
        return this.learners;
    }
    
    // Update learner information
    updateLearner(learnerId, learnerData) {
        const learner = this.findLearnerById(learnerId);
        if (learner) {
            Object.assign(learner, learnerData);
            return learner;
        }
        return null;
    }
}

// Function to create learner object
function createLearner(learnerName, learnerId) {
    const learner = {
        name: learnerName,
        id: learnerId,
        email: null
    };
    return learner;
}

// Example usage
const learnerService = new LearnerService();
const newLearner = createLearner("John Doe", 12345);
learnerService.addLearner(newLearner);

