#include <iostream>
#include <string>
#include <vector>

// Learner structure
struct Learner {
    std::string learnerName;
    int learnerId;
    std::string learnerEmail;
};

// Function to display learner information
void displayLearnerInfo(const Learner& learner) {
    std::cout << "Learner: " << learner.learnerName 
              << " (ID: " << learner.learnerId << ")" << std::endl;
}

// Function to create learner
Learner createLearner(std::string learnerName, int learnerId) {
    Learner newLearner;
    newLearner.learnerName = learnerName;
    newLearner.learnerId = learnerId;
    return newLearner;
}

int main() {
    // Create a vector of learners
    std::vector<Learner> learners;
    
    // Create and add learner
    Learner learner = createLearner("Alice", 1001);
    learners.push_back(learner);
    
    // Display learner info
    displayLearnerInfo(learner);
    
    return 0;
}

