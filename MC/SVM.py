import  numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing  import LabelEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.model_selection import GridSearchCV
Dataset = pd.read_csv("titanic.csv", header =  0)
bins = [0, 18, 30, 45, 60, 100]
labels = ['<18', '18-30', '31-45', '46-60', '60+']
Dataset['Age_Group'] = pd.cut(Dataset['Age'], bins=bins, labels=labels)

x_1 = Dataset.iloc[:,2:3]
x_2 = Dataset.iloc[:,4:8]
X = pd.concat([x_1, x_2], axis=1).values
Y= Dataset.iloc[:,1]

#
# X['Age'] =  X['Age'].fillna(X['Age'].mean())
# print(X.isna().sum())
# print(X)
si = SimpleImputer(missing_values=np.nan, strategy= "mean")
X[:,2:4] = si.fit_transform(X[:,2:4])

lb = LabelEncoder()
X[:,1] = lb.fit_transform(X[:,1])

x_train, x_test, y_train, y_test = train_test_split(X,Y, test_size=0.1,random_state=42)
# for col in ['Pclass','Sex','Age', 'SibSp', 'Parch']:
#     print(f"{col}: {Dataset[col].nunique()} giá trị phân biệt")
sd_1 = StandardScaler()
x_train = sd_1.fit_transform(x_train)
x_test = sd_1.transform(x_test)

model = SVC()

parameter_grid = {
     'C': [0.1, 1, 10],
    'kernel': ['linear', 'poly', 'rbf', 'sigmoid'],
    'degree': [2,3,4]
}
grid_search = GridSearchCV(model, parameter_grid, cv=5)
grid_search.fit(x_train, y_train)
best_pram = grid_search.best_params_

best_SVM = SVC(**best_pram)
best_SVM.fit(x_train,y_train)

y_pred = best_SVM.predict(x_test)
print(classification_report(y_test,y_pred))
# fig,((ax1,ax2),(ax3,ax4)) = plt.subplots(2,2, figsize=(100,100))
# sns.countplot(data=Dataset, x='Sex', hue='Survived', ax=ax1)
# sns.countplot(data=Dataset, x='Age_Group', hue='Survived', ax=ax3)
# sns.scatterplot(data=Dataset, x='Age', y='Sex', hue='Survived', ax=ax2)

# plt.show()
