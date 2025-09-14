#-------------------------------------------------------------------------
# AUTHOR: Earaga Sellvan Govindaraja Leelvathi
# FILENAME: decision_tree.py
# SPECIFICATION: Program to build a decision tree for contact lens recommendation
# FOR: CS 4210- Assignment #1
# TIME SPENT: 2 hours
#-----------------------------------------------------------*/

#IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH AS numpy OR pandas. You have to work here only with standard
# dictionaries, lists, and arrays

#importing some Python libraries
from sklearn import tree
import matplotlib.pyplot as plt
import csv
db = []
X = []
Y = []

#reading the data in a csv file
with open('contact_lens.csv', 'r') as csvfile:
  reader = csv.reader(csvfile)
  for i, row in enumerate(reader):
      if i > 0: #skipping the header
         db.append (row)

#encode the original categorical training features into numbers and add to the 4D array X.
#--> add your Python code here

# Create encoding dictionaries for each feature
# Age: Young=0, Prepresbyopic=1, Presbyopic=2
# Spectacle: Myope=0, Hypermetrope=1  
# Astigmatism: No=0, Yes=1
# Tear: Reduced=0, Normal=1

for row in db:
    encoded_features = []
    
    # Encode Age
    if row[0] == 'Young':
        encoded_features.append(0)
    elif row[0] == 'Prepresbyopic':
        encoded_features.append(1)
    else:  # Presbyopic
        encoded_features.append(2)
    
    # Encode Spectacle Prescription
    if row[1] == 'Myope':
        encoded_features.append(0)
    else:  # Hypermetrope
        encoded_features.append(1)
    
    # Encode Astigmatism
    if row[2] == 'No':
        encoded_features.append(0)
    else:  # Yes
        encoded_features.append(1)
    
    # Encode Tear Production Rate
    if row[3] == 'Reduced':
        encoded_features.append(0)
    else:  # Normal
        encoded_features.append(1)
    
    X.append(encoded_features)

#encode the original categorical training classes into numbers and add to the vector Y.
#--> add your Python code here

# Encode the target variable (Recommended Lenses)
# No=0, Yes=1
for row in db:
    # Strip any whitespace from the target value
    lenses_value = row[4].strip()
    
    if lenses_value == 'No':
        Y.append(0)
    else:  # Yes
        Y.append(1)

#fitting the decision tree to the data using entropy as your impurity measure
#--> add your Python code here

# Create decision tree classifier with entropy criterion
clf = tree.DecisionTreeClassifier(criterion='entropy')

# Train the model
clf = clf.fit(X, Y)

#plotting the decision tree
tree.plot_tree(clf, feature_names=['Age', 'Spectacle', 'Astigmatism', 'Tear'], class_names=['Yes','No'], filled=True, rounded=True)
plt.show()