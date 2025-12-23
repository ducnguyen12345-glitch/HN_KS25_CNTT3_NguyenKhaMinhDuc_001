# Learner module for Python
class Learner:
    """Learner class to represent a learner"""
    
    def __init__(self, learner_name, learner_id):
        self.learner_name = learner_name
        self.learner_id = learner_id
        self.learner_email = None
    
    def get_learner_info(self):
        """Get learner information"""
        return f"Learner: {self.learner_name} (ID: {self.learner_id})"
    
    def set_learner_email(self, learner_email):
        """Set learner email"""
        self.learner_email = learner_email

# Function to create learner
def create_learner(learner_name, learner_id):
    learner = Learner(learner_name, learner_id)
    return learner

# List of learners
learners = []

# Add learner to list
def add_learner(learner):
    learners.append(learner)

